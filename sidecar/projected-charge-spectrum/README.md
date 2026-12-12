# Projected free spectra and charge superadditivity on a sublattice

**投影自由谱与子格荷超可加性**

Theorem 3.2 gives exact superadditivity on a charge sublattice for the invariants of a mixed free Fock spectrum under any compact flavour group satisfying the stated hypotheses. Section 4 computes the least unit uniform over independent energy lists in the diagonal model. Theorem 4.3 and its unpaired counterpart determine sharp multipliers of the relevant least common multiples. Theorem 5.1 identifies three as the least unit for one nonabelian free-field projection. Theorem 6.3 changes the local theory to realize a prescribed torus ray. The universal interacting CFT question remains open.

定理 3.2 处理允许任意紧味群、不同荷权和玻费混合占据的完整不变谱。第 4 节在对角模型中求出对独立选取的能量序列一致适用的最小单位。定理 4.3 及其后的不成对情形分别给出以相应最小公倍数为基准的最优乘数。定理 5.1 对一个非阿贝尔自由场投影求出所有正整数中最小的可行单位三。定理 6.3 通过改变局域理论实现指定联合荷射线。一般相互作用 CFT 的全称命题仍未解决。

## Reading guide · 阅读入口

| Material | 中文 | English |
| --- | --- | --- |
| Article with bibliography · 论文全文及参考文献 | [PDF · 18 页](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) | [PDF · 19 pages](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) |
| Significance · 重要性说明 | [PDF · 2 页](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) | [PDF · 2 pages](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) |
| Formalization statement · 形式化陈述 | [中文](lean/result.zh.md) | [English](lean/result.en.md) |
| Minimum uniform unit · 一致最小单位 | [中文](lean/uniform.zh.md) | [English](lean/uniform.en.md) |

* [Statement and proof map · 结论与证据](MAP.md) links the article numbers to the actual Lean declarations and separates the paper arguments from the compiled results. The fixed-point argument and the nonabelian spectrum are proved in the article. The supplied Lean development also covers diagonal projection, the least uniform unit for presented kernels, signed convolution and the two multiplier thresholds. There is no Comparator acceptance for problem 93.
* [Prior work and corrections · 查重与勘误](PRIOR.md) identifies the original question, fixed versions, physical precedents, known lattice-point results and reused proofs. The article states all assumptions needed from the private question. The public formulation of the weak inequality is [§3.6 of Cuomo, Rastelli and Sharon](https://arxiv.org/html/2406.19441v2#S3.SS6).
* [Independent Lean project · 独立工程](lean/README.md) contains the source, toolchain and dependency pins, [original build evidence](lean/audit/build.txt), [audit output](lean/audit/lean.txt) and [licence record](lean/vendor/README.md). The detailed source statements use their own numbering.

A short route through the proof starts with (6)–(7), the exact row costs and sector minimum. Compare (13)–(14), where one fixed fermionic spectrum defeats every smaller positive multiplier, with (15)–(17), where a failed split is repaired by two alternative labels. In the latter case the two sufficient formulas give 12 and 6 but the smallest working unit is 3.

阅读时可先看式 (6)–(7) 的逐行能量与完整最低谱，再将式 (13)–(14) 中同一个费米谱对较小乘数的同时违背，与式 (15)–(17) 中另选标签保住不等式的例子对照。前者只比较最小公倍数的正倍数，后者给出的两个充分单位是 12 和 6，真正的最小单位却是 3。

## Reproduction · 复现

This directory is a standalone review copy. Relative links work with this folder as the root. It needs no private repository, version history, absolute path, editable profile or local cache. With Python 3.10 or later and Poppler's `pdfinfo`, `pdffonts` and `pdftotext` on the path, run the following from this directory. A plain `python3 -B` can replace `uv run --no-project python -B`.

```sh
uv run --no-project python -B check.py
uv run --no-project python -B example.py
(cd output/pdf && shasum -a 256 -c SHA256SUMS)
```

The [integrity check](check.py) compares the sources and saved evidence with the supplied digests, checks paired equations, citations and references, and inspects the text layer, links, embedded fonts and PDF metadata. It does not run Lean. The [finite calculation](example.py) takes the weight-zero minus weight-two coefficient of the ordinary Fock character through energy 12 and independently minimizes the reduced cost. It also checks the signed four-pair minimum at 60 and 120, both penalty branches for four and five pairs, and the unpaired examples at least common multiples 42 and 1806. These checks use integer arithmetic and exact fractions.

以上命令只检查文件、PDF 和算例，不调用 Lean。双重态算例在能量 12 以内覆盖荷 $-12$ 至 $12$ 的最低谱。四对费米子另有 $f(60)=61$、$f(120)=120$ 的直接计算。对阈值族，四对和五对时的前两段额外代价分别为 $(1,0,5)$ 和 $(1,42,0,41,82)$。含单个负荷种类时，最小公倍数为 42 和 1806 的两个例子也都出现了严格下降。完整量词由论文证明，有限数值仅用于交叉检查。

## Typesetting · 排版

The four sources share [style.tex](tex/style.tex) and the papers share [reference.tex](tex/reference.tex). They use XeLaTeX with TeX Live 2025, STIX Two Text and Math, Libertinus Sans, Inconsolata and Fandol. The style loads `yurie-thm` when available and otherwise uses `amsthm` with the same numbering. Bibliography entries are typeset directly. No bibliography processor is needed.

Each entry starts with an engine directive for a configured `latexmk`. On an independent standard installation, the following shell loop makes the engine and output directory explicit and compiles one document at a time.

```sh
export SOURCE_DATE_EPOCH=1797033600 TZ=UTC
(
    cd tex || exit 1
    for doc in paper-en paper-zh significance-en significance-zh
    do
        latexmk -norc -xelatex -halt-on-error -interaction=nonstopmode -outdir=.aux "$doc.tex" || exit 1
    done
)
uv run --no-project python -B check.py --logs
```

The optional log check verifies that the inputs match the latexmk file database and compares both editions' labels and bibliography numbers in `tex/.aux/`. The delivered PDFs and [their digests](output/pdf/SHA256SUMS) remain in `output/pdf/`. A different TeX setup can change pagination and binary hashes. Build logs and SyncTeX files can contain system paths and are excluded from the review files.

四份主文件可在普通 TeX Live 环境中逐份编译。重建文件位于 `tex/.aux/`，不覆盖审阅版 PDF。重新编译时字体和宏包版本可能影响分页及二进制摘要。匿名副本只需本目录中的交付文件，TeX 临时日志、同步定位文件和依赖缓存无需移交。

## Review record · 审阅记录

The review PDFs were built from the paired XeLaTeX sources. The final logs for all four documents contained no missing characters, unresolved citations or references, overfull or underfull boxes, or package warnings. All 17 numbered equations and 22 bibliography items agree between the two main editions. A second build of all four documents without the optional theorem package or user configuration produced identical page counts and identical text under PDF extraction. The [full archive list](SHA256SUMS) identifies the distributed files apart from the list itself.

交付前的校验涵盖四份 PDF、嵌入字体、匿名元数据、46 处双语陈列公式与编号、书目及本目录中的相对链接。独立环境不加载可选的定理宏包与用户配置，四份文件重建后的页数和提取文本均与审阅版一致。按随附版本恢复时，可先在根目录运行 `shasum -a 256 -c SHA256SUMS` 核对整套文件，再对照第 3、4、5、6 节的结论范围。未在制作审阅副本时重新运行 Lean 或 Comparator。

## Use of the material · 使用范围

This copy is prepared for private review. The [third-party licences and change descriptions](lean/vendor/README.md) apply to their respective source extracts. Dependencies are identified in the [dependency notice](lean/dependency.md). No public licence or release authorization for the paper or original code is implied.

本稿供独立审阅。保留第三方源码许可及修改说明。论文及自有证明的公开授权与署名另行确定。
