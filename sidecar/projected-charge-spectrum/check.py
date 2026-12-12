"""Check the review files, cross-language structure and optional XeLaTeX logs.

This read-only script never runs a TeX engine, Lean, Lake or a proof checker.
"""
import argparse
from collections import Counter
from hashlib import md5, sha256
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
TEX = ROOT / "tex"
PDF = ROOT / "output/pdf"
LANGUAGES = ("en", "zh")
KINDS = ("paper", "significance")
LOCAL = re.compile(
    r"(?i)(?:file:/{2}|/(?:Users|home|private/var|var/folders)/[^\s/]+/|[a-z]:\\Users\\)"
)


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def digest_set(path, base=None):
    base = base or path.parent
    found = set()
    for row in path.read_text().splitlines():
        digest, name = row.split("  ", 1)
        target = base / name
        require(target.is_file() and not target.is_symlink(), f"Missing file or symlink at {name}")
        require(target.resolve().is_relative_to(base), f"Path outside package at {name}")
        require(name not in found, f"Repeated manifest entry for {name}")
        require(sha256(target.read_bytes()).hexdigest() == digest, f"Hash mismatch for {name}")
        found.add(name)
    return found


def math_displays(source):
    blocks = re.findall(
        r"\\begin\{(?:equation|align)\*?\}(.*?)\\end\{(?:equation|align)\*?\}",
        source, flags=re.S
    )
    return [re.sub(r"\s+", "", x).replace("为奇数", "odd").replace("为偶数", "even")
            for x in blocks]


def tex_inputs(stem):
    """Collect literal TeX inputs, recursively, under the supplied source tree."""
    paths = set()
    pending = [f"{stem}.tex"]
    while pending:
        name = pending.pop()
        if name in paths:
            continue
        path = TEX / name
        require(path.resolve().is_relative_to(TEX) and path.is_file(), f"Bad input {name}")
        paths.add(name)
        pending += re.findall(r"\\input\{([^}]+)\}", path.read_text())
    return paths


def check_sources():
    files = [{p.name for p in (TEX / lang).glob("*.tex")} for lang in LANGUAGES]
    require(files[0] == files[1], "Unpaired TeX source")
    count = 0
    for name in sorted(files[0]):
        en, zh = ((TEX / lang / name).read_text() for lang in LANGUAGES)
        displays = math_displays(en)
        require(displays == math_displays(zh), f"Displayed mathematics differs in {name}")
        count += len(displays)
        for pattern in (
            r"\\(?:begin|end)\{[^}]+\}", r"\\label\{[^}]+\}",
            r"\\(?:eqref|ref|hyperref)[\[{]([^}\]]+)",
            r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", r"\\arxiv\{([^}]+)\}",
        ):
            require(Counter(re.findall(pattern, en)) == Counter(re.findall(pattern, zh)),
                    f"Structure or references differ in {name} ({pattern})")
    text = "\n".join(p.read_text() for p in (TEX / "en").glob("*.tex"))
    used = set(re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", text))
    bib = re.findall(r"\\bibitem\{([^}]+)\}", (TEX / "reference.tex").read_text())
    require(used == set(bib) and len(bib) == len(used), "Bibliography coverage mismatch")
    for name in ("paper", "significance"):
        trees = []
        for lang in LANGUAGES:
            main = (TEX / f"{name}-{lang}.tex").read_text()
            paths = re.findall(r"\\input\{([^}]+)\}", main)
            require(all((TEX / x).is_file() for x in paths), "Missing TeX input")
            trees.append([Path(x).name for x in paths])
        require(trees[0] == trees[1], f"Reading order differs in {name}")
    used_files = set().union(*(tex_inputs(f"{kind}-{lang}") for kind in KINDS for lang in LANGUAGES))
    all_files = {str(p.relative_to(TEX)) for folder in (TEX, TEX / "en", TEX / "zh")
                 for p in folder.glob("*.tex")}
    require(used_files == all_files, "Unreferenced TeX source")
    print(f"TeX: {len(files[0])} paired sources, {count} paired displays, {len(bib)} bibliography entries.")


def run(*args):
    return subprocess.check_output(args, text=True, encoding="utf-8")


def check_pdf(path, kind, lang):
    info = run("pdfinfo", str(path))
    meta = run("pdfinfo", "-meta", str(path))
    links = re.findall(r"Annotation\s+(\S+)", run("pdfinfo", "-url", str(path)))
    pages = int(re.search(r"(?m)^Pages:\s+(\d+)", info).group(1))
    require(pages > 0 and (kind == "paper" or pages == 2), f"Page count at {path.name}")
    require(not re.search(r"(?m)^Author:[ \t]*\S", info), f"Author metadata in {path.name}")
    require(re.search(r"Creator:\s+XeLaTeX", info),
            f"Unexpected PDF creator at {path.name}")
    require(all(x.startswith("https://") for x in links), f"Unexpected link scheme at {path.name}")
    text = run("pdftotext", "-layout", str(path), "-")
    require(not LOCAL.search("\n".join([info, meta, text, *links])), f"Local reference in {path.name}")
    require("\ufffd" not in text and "??" not in text, f"Text extraction issue in {path.name}")
    require(len([s for s in text.split("\f") if s.strip()]) == pages, "Missing text layer")
    required = ["Fock", "Lean", "Comparator", "60", "120", "arXiv"]
    required.append("超可加性" if lang == "zh" else "superadditivity")
    if kind == "paper":
        required.append("参考文献" if lang == "zh" else "References")
    for token in required:
        require(token in text, f"Missing {token} in {path.name}")
    fonts = run("pdffonts", str(path)).splitlines()[2:]
    require(fonts and all(row.split()[-5] == "yes" for row in fonts),
            f"Missing or unembedded font in {path.name}")
    print(f"{path.name}: {pages} pages, {len(set(links))} distinct URLs, {len(fonts)} embedded fonts.")
    return set(links)


def check_links():
    count = 0
    for file in [*ROOT.glob("*.md"), *(ROOT / "lean").rglob("*.md")]:
        if ".lake" in file.parts:
            continue
        for target in re.findall(r"\]\(([^()#\s]+)(?:#[^)]+)?\)", file.read_text()):
            if target.startswith("https://"):
                continue
            dest = (file.parent / target).resolve()
            require(dest.is_relative_to(ROOT) and dest.exists(), f"Unresolved link {target} in {file}")
            count += 1
    print(f"Documentation: {count} local links resolve.")


def check_logs():
    for kind in KINDS:
        pairs = []
        for lang in LANGUAGES:
            stem = f"{kind}-{lang}"
            log = (TEX / ".aux" / (stem + ".log")).read_text(errors="replace")
            bad = re.findall(
                r"^(?:!.*|.*(?:Warning:|Missing character:|Overfull \\[hv]box|"
                r"Underfull \\[hv]box|undefined references|undefined citations|multiply defined).*)$",
                log, flags=re.M
            )
            require(not bad and "Output written on" in log, f"Review log for {stem}: {bad[:5]}")
            # latexmk stores MD5 values for detecting stale inputs.
            db = (TEX / ".aux" / (stem + ".fdb_latexmk")).read_text()
            records = re.findall(r'^ +"([^"]+\.tex)" [0-9.]+ [0-9]+ ([a-f0-9]{32})', db, re.M)
            hashes = {Path(x).resolve() if Path(x).is_absolute() else (TEX / x).resolve(): h
                      for x, h in records}
            for name in tex_inputs(stem):
                path = (TEX / name).resolve()
                require(hashes.get(path) == md5(path.read_bytes()).hexdigest(),
                        f"Unrecorded or changed input for {stem}: {name}")
            aux = (TEX / ".aux" / (stem + ".aux")).read_text()
            pairs.append((
                re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux, re.M),
                re.findall(r"^\\bibcite\{([^}]+)\}\{([^}]+)\}", aux, re.M),
            ))
        require(pairs[0] == pairs[1], f"Numbering differs between {kind} editions")
        print(f"{kind}: clean build logs and matching numbering.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--logs", action="store_true", help="also inspect local tex/.aux output")
    args = parser.parse_args()
    check_sources()
    check_links()
    if args.logs:
        check_logs()
    lean = digest_set(ROOT / "lean/audit/SHA256", ROOT / "lean")
    print(f"Source and evidence hashes: {len(lean)} pinned files.")
    pdfs = digest_set(PDF / "SHA256SUMS")
    require(pdfs == {f"{a}-{b}.pdf" for a in KINDS for b in LANGUAGES}, "Review PDF set differs")
    for kind in KINDS:
        links = [check_pdf(PDF / f"{kind}-{lang}.pdf", kind, lang) for lang in LANGUAGES]
        require(links[0] == links[1], f"Different URLs in {kind} editions")


if __name__ == "__main__":
    main()
