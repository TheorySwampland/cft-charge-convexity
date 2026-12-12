# Diagonal projection and occupation · 对角投影与占据谱

This is a standalone Lean project. The mathematical article can be read without it. The [proof map](../MAP.md) identifies which statements have formal counterparts. The [source inventory](audit/SHA256) covers the fixed files copied from the audited project, including the original audit output. The TeX build is independent of Lean.

此目录是独立工程。入口为 [Occupation.lean](Occupation.lean)，[Audit.lean](Audit.lean) 只用于审计。无需私有仓或上级目录即可恢复。同行检查可先从[完整类型和公理输出](audit/lean.txt)及[定理对照](../MAP.md)开始。

## Recorded evidence · 现有证据

* The supplied revision `7391981292ad284694132e6e622af849b16a138d` records a successful [incremental build](audit/build.txt) and [audit](audit/lean.txt). The inventory covers 1,021 declarations in 40 project modules. The audit prints 86 declaration types and 95 named axiom reports. The proof includes the two exact minimum formulas, the defect, the paired and unpaired multiplier thresholds and the least uniform unit. See also the [uniform statement](uniform.en.md) and [一致荷单位](uniform.zh.md).
* The earlier core revision `e3dd66422d5942794019bee62df887914703312a` records a successful `lake build +Occupation` and `lake env lean -j1 Audit.lean`. Its [transcript](audit/core.txt) prints 45 declaration types and 52 explicit axiom queries, with expanded predicates and four evaluations. The inventory covered 617 declarations from 25 project modules. Both inventories permitted only the transitive axiom dependencies `propext`, `Classical.choice` and `Quot.sound`.
* All 41 Lean files, the locked configuration, third-party material, statements, scripts and transcripts match the supplied revision byte for byte. This independent guide replaces the environment-specific project README. The only adjusted entry in the 61-file manifest is the digest of this guide. The [source map](map.md) refers to the [English](result.en.md) and [Chinese](result.zh.md) statements of the formalization. Their local numbering is independent of the journal article.
* File digests can identify these sources and this output. Reading a saved transcript or matching a digest does not re-elaborate a proof. No new Lean execution was performed to prepare this review copy. There is no Comparator acceptance of the full CFT statement.
* 当前版本的构建和公理输出都已随附，40 个工程模块、1,021 个声明。更早的 25 模块记录只用于追溯首次验收的范围。41 个 Lean 文件、依赖、许可、脚本和原始日志均与固定提交逐字节一致，本说明为独立使用改写，校验表只更新了本文件对应的一行。
* 对角作用在配置的复平方可和空间上实现，不变子空间、闭线性张成、正交投影和联合点谱均有形式化定义。一般紧群的 Schur 分解、局域流与 OPE、环面射线归约及非阿贝尔双重态的最小单位均在论文中另证。

## Reproduction · 独立复现

Run the following file check in this directory. It uses no compiler and requires no network.

```sh
shasum -a 256 -c audit/SHA256
```

For an independent rebuild in a fresh copy, install elan, Git and the [specified Lean toolchain](lean-toolchain). Lake reads [lakefile.toml](lakefile.toml) and [lake-manifest.json](lake-manifest.json). The latter pins Mathlib and its transitive packages. The first run needs the dependencies and, if desired, their binary cache. Keep the manifest unchanged.

```sh
export LEAN_NUM_THREADS=1
lake exe cache get
lake build +Occupation
lake env lean -j1 Audit.lean
```

The cache command is optional when the exact dependencies have already been built. The [optional cache helper](script/cache.py) can use an existing locally compiled Mathlib tree after checking its pinned revisions. Check the exit status of each command and compare the printed declarations, axiom dependencies, inventory and evaluations with the supplied evidence. The eight numerical evaluations are examples and do not serve as proof hypotheses. No local package override, compiled object, personal configuration, Git history or Atlas checkout is required.

上述命令是供独立环境使用的复现入口。先核对文件，再在干净副本内按锁定版本构建并运行审计。核对退出状态、声明类型、传递公理、模块清单和示例值。审计文件不进入证明的导入链。

## Licence · 许可

The [vendor record](vendor/README.md) specifies the exact upstream sources and adaptations. The accompanying Apache-2.0 texts apply to the respective extracts from [OpenAI](vendor/openai/LICENSE), [Google DeepMind](vendor/deepmind/LICENSE) and [Tau Ceti](vendor/tauceti/LICENSE). The [dependency record](dependency.md) and [revision comparison](audit/checkout.txt) describe the external packages. No package cache or TeX software is distributed. No additional public licence is granted here for the article or original proof files.

保留各移植部分的来源、署名、修改说明与许可文本。外部工具链和依赖按其各自条款使用。随附的第三方许可不自动延伸到论文或其余原创文件。
