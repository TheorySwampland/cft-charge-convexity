# Statement and proof map · 论文结论与证据对照

The English and Chinese papers share the numbers below. All declaration names are relative to `Occupation`. The [Lean statements](lean/result.en.md) and [中文形式化陈述](lean/result.zh.md) use their own numbering. The [project map](lean/map.md) goes one step further into the source modules. Details of the uniform tests are given in [English](lean/uniform.en.md) and [中文](lean/uniform.zh.md).

两版论文共用下表的定理号与公式号。编译与公理记录来自所附固定版本。论文的完整紧群论证、局域场论证和一般 CFT 命题都没有 Comparator 验收。形式化工程不依赖 Atlas 题面仓。

## Reading the evidence · 如何理解核验记录

* **Paper / 纸面证明** denotes a mathematical argument in both editions, with its stated hypotheses. No formal verification of that passage is asserted.
* **Built and audited / 已编译并有公理记录** denotes declarations in the recorded [successful build](lean/audit/build.txt) and [audit](lean/audit/lean.txt) at `7391981292ad284694132e6e622af849b16a138d`. The audit enumerates 1,021 declarations from 40 project modules, prints 86 types and 95 named axiom reports, and checks transitive dependencies against `propext`, `Classical.choice` and `Quot.sound`. The [617-declaration transcript](lean/audit/core.txt) belongs to the earlier core revision `e3dd66422d5942794019bee62df887914703312a`. The two counts overlap.
* **Comparator / 题面验收** would require an independently fixed statement connecting all field-theory assumptions on the same radial Hilbert space. The statement review at `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` records this as blocked. The earlier conditional sequence result with a negative intercept was removed from that target. No declaration below has been accepted as a solution to the full question.
* **Finite check / 有限检验** denotes an independent arithmetic or character computation in [example.py](example.py). It provides sample values and multiplicities. The universal statements use proofs.

## Correspondence · 逐项对照

| Article / 正文 | Evidence / 证据 | Extent / 范围 |
| --- | --- | --- |
| §1, (1) | [Sector](lean/Occupation/Sector.lean), `OnLattice` and `Attained` | Built and audited for energy sets. Empty fibres are empty sets. All positive multiples have separate nonemptiness proofs. No use of the real infimum of an empty set as a physical energy |
| Theorem 2.1, (2)–(4) | [Block](lean/Occupation/Block.lean), `extract`. [Label](lean/Occupation/Label.lean), `splitLabel`, `label_attained`, `label_onLattice` | Built and audited. Formal inputs include finite generation, an integer-valued additive charge positive somewhere, and a finite nonnegative superadditive cost. Multiplicities label actual occurrences |
| §2, (5) | [Residue](lean/Occupation/Residue.lean), `complementary_residues`, `extract_absolute`. [Absolute](lean/Occupation/Absolute.lean), `absolute_onLattice_with` | Built and audited for every multiplier at least the stated bound. Lean groups signed totals by magnitude. The paper also explains cancellation and the classical positive slice |
| Definition 3.1, Theorem 3.2, Lemmas 3.3 and 3.4, (6)–(7) | [English proof](tex/en/compact.tex) · [中文证明](tex/zh/compact.tex) | Paper. Ordinary and dual Cauchy decomposition, nonvanishing of the mode factors, tableau minimum, auxiliary domain, highest-weight lines, Haar averaging and exact identification of the complete invariant spectrum. The general label comparison alone cannot replace these steps |
| Theorem 4.1, (8)–(9) | [Mode](lean/Occupation/Mode.lean), `Statistic.fermion_min`, `groundEnergy_isLeast`. [Constraint](lean/Occupation/Constraint.lean), `kernel_fg`, `occupationSpectrum`. [Cutoff](lean/Occupation/Cutoff.lean), `finite_cutoff` | Built and audited. Bosonic multisets, fermionic finite subsets and an arbitrary abelian target, including torsion. Nondecreasing nonnegative lists suffice for minima. Positive first levels and divergence are used for finite cutoffs |
| Theorem 4.1, (10) | [ZeroSum](lean/Occupation/ZeroSum.lean), [Generate](lean/Occupation/Generate.lean), [Effective](lean/Occupation/Effective.lean), `Algorithm.effectiveSpectrum` | Built and audited. The executable construction uses an enumerated finite abelian group with decidable equality, finitely many integer rows and evaluable charge data. Applying `Projection.withPresentation` requires equality of this kernel with the character kernel. No general compact invariant ring is computed |
| §4, fixed coordinates and normalized example | [Action](lean/Occupation/Action.lean), [Projection](lean/Occupation/Projection.lean), [Normalization](lean/Occupation/Normalization.lean), [Comparison](lean/Occupation/Comparison.lean) | Built and audited. `Projection.invariant_projection`, `fixedSpectrum_eq` and `projectedSpectrum` in the same namespace, `Projection.projectedAbsolute` and `Example.mixed_projection`. Input is a diagonal character basis. Passage to that basis from an abstract compact abelian action is on paper |
| §4, (11) and the even-sublattice obstruction | [Convolution](lean/Occupation/Convolution.lean), `weightedConvolution`, `weightedPositive`. [Absolute](lean/Occupation/Absolute.lean), `weightedReduced_with`. [Free](lean/Occupation/Free.lean), `Free.freeSpectrum`. [Obstruction](lean/Occupation/Obstruction.lean), `Obstruction.weak_not_closed` | Built and audited. One bound counts nonzero coefficients with repetitions, the other counts distinct magnitudes. The even-sublattice obstruction is a sequence model |
| Lemma 4.2 and the finite uniform test | [Split](lean/Occupation/Uniform/Split.lean), [Barrier](lean/Occupation/Uniform/Barrier.lean), [Test](lean/Occupation/Uniform/Test.lean), [Least](lean/Occupation/Uniform/Least.lean), [Projection](lean/Occupation/Uniform/Projection.lean) | Built and audited. `Uniform.all_iff_fermions`, `Uniform.all_iff_splits`, `Uniform.test_all`, `Uniform.leastUnit_spec`, `Algorithm.optimalUnit_spec` and `Projection.optimalPresented`. The necessity argument varies fermionic lists independently. Lean uses integer costs with a large jump outside the box where the paper uses a small positive baseline. When changing from equations to characters, the two kernels and charges must agree |
| §4, (12) | [Capacity](lean/Occupation/Capacity.lean), `Capacity.least_iff_fits`, `Capacity.Four.minimum_sixty`, `Capacity.Four.minimum_full`. [Comparison](lean/Occupation/Comparison.lean), `Capacity.Four.first_lcm_multiple` | Built and audited. The exact minima at charges 60 and 120 are 61 and 120. Unit 60 fails, unit 120 works. The counting obstruction by itself would be insufficient |
| Theorem 4.3, (13)–(14) | [Arithmetic](lean/Occupation/Sharp/Arithmetic.lean), [Tower](lean/Occupation/Sharp/Tower.lean), [Minimum](lean/Occupation/Sharp/Minimum.lean), [Optimal](lean/Occupation/Sharp/Optimal.lean) | Built and audited. `Sharp.Family.first_minimum`, `second_minimum`, `defect`, `threshold` and `Sharp.sharp_multiplier`. One fixed system for each cardinality works at $ML$ exactly for $M\ge t$, both for configurations and for the signed convolution. Units outside $L\mathbb Z$ are unrestricted by this statement |
| §4, paired uniformity | [Paired](lean/Occupation/Uniform/Paired.lean), `Uniform.Paired.lcm_dvd` and `Uniform.sharp_uniform` | Built and audited. At the exhibited weights a unit uniform over all paired lists, equivalently over the specified factor class there, must be $ML$ with $M\ge t$. Outside the LCM progression, different units can require different witnesses |
| §4, one unpaired negative species | [Box](lean/Occupation/Signed/Box.lean), [Free](lean/Occupation/Signed/Free.lean), [Tower](lean/Occupation/Signed/Tower.lean), [Optimal](lean/Occupation/Signed/Optimal.lean) | Built and audited. `Signed.Family.low` and `high` give the two bounds and `Signed.sharp_positive` gives the threshold. The named violation is $f(2uL)<2f(uL)$. The stronger $f(2uL)<f(uL)$ in the paper follows by comparing those bounds with $2u-t\le u-1$ |
| Theorem 5.1, (15)–(17) | [English](tex/en/doublet.tex) · [中文](tex/zh/doublet.tex) · [character check](example.py) | Paper and finite check. For the nonabelian doublet the least unit is three among **all** positive units. Character multiplicities provide a separate check through energy 12 |
| Lemmas 6.1 and 6.2, Theorem 6.3 | [English](tex/en/ray.tex) · [中文](tex/zh/ray.tex) | Paper. Invariant local fields, Ward generators, charge support, torus rays and the change of theory under the universal quantifier |
| §7 | [English](tex/en/limit.tex) · [中文](tex/zh/limit.tex) | Conditional implication for an expansion of the true minimum. No generic interacting spectrum, no proof of the full conjecture and no admissible counterexample |

## Notation · 记号

* 模编号在正文中始于一，Lean 中始于零。正文的 $j>c_i$ 对应 `j ≥ c i`，$(j-h_i)_+$ 对应自然数截断减法 `j + 1 - h i`。式 (13) 的 $C=t d_*$ 是 `Sharp.Family.scale`。`special` 指特殊分母 $P-1$ 的坐标，另一个权一坐标单独保留。
* 引理 4.2 的一致性允许各类能量序列独立改变。在这个量词下，可以用整数零和长度界检验生成元的有限个和，得到与所选生成系无关的一致最小单位。这并不计算任意一组已给定的能量序列的最小单位。共轭的正负荷共用能量序列时，另用容量例子检验整除性。
* 分拆时按不同正荷计数得到式 (3)，按不同非零荷的绝对值计数得到式 (5)。式 (11) 还允许把所有非零系数按重数计入乘数。不同的充分单位不必相同，不能据此把它们的最大公因数也当作充分单位。
* 在配置 Hilbert 空间上，Lean 为被舍去的正交补定义了平凡的辅助圆周作用。真实荷只在不变空间上取值。对角联合点谱定理不预设完整母空间已有整荷，也不把特征值集合自动等同于一般无界自伴算子的全谱。
* 四对粒子的例子与任意对数的精确阈值族都只指定离散模能量。非阿贝尔双重态的结论则用自由保形标量和旋量的实际低能级。与局域场论的衔接须逐项满足第 6 节条件。

## Provenance · 数学底稿

All arguments needed to read the paper are included. The following immutable identifiers distinguish source versions without requiring access to a private repository.

| Source | Fixed identifier | Reuse |
| --- | --- | --- |
| Problem 93 | `9f811886c696525c472ce3a4f9b37a9a16d9c777` | The statement has SHA-256 `c705169a947c5d4ceccc57635cb439dd5276ecf79d5b56acd1fbce4d5d910814`. The earlier copies change only two link lines |
| Problem register | `80b349390de2c480860d01aba823b4a89a38a2a8` | Records partial progress. Its historical assessment did not independently verify the proofs |
| Product spectrum and charge support | `31d7ca168067b994ddb8f9cbd3a9fa31449b59de` | Signed factor allocation, the weak-factor obstruction, free filling and the spacelike clustering argument |
| Compact invariant spectrum and torus ray | `2b73a713d7c90aa2cedcfd7ee70db6b8a544a82b` | `compact.md`, SHA-256 `b8b198dea1211dd1731a0770c53f7c023e5e133ee96d95dcb853e72654b89d38`. `ray.md`, SHA-256 `7ed0f6e63ff0b2e58003cb2a6d35745093494bcf56e7c718e292bc54b9398703` |
| Scope review | SHA-256 `ce4507d676ba39b9710661e7c9547c02331c4d340fcb1d55bd201aa86ee81a4e` | The diagonal-action specification, the distinction between positive values and occurrences, and the charge-one example |
| Paired-tower milestone | `b2baf00c4c4a01453068ca4f4d474d913a443ab4` | First fixed version used here for the exact two charge windows and paired multiplier threshold. Both results are included in the supplied audit |
| Formalization | `7391981292ad284694132e6e622af849b16a138d`, source tree `b4688052dc1de6a4a7d1bfe7e393b0cb956539ee` | All proof files, licensing notices and original transcripts are byte-identical. Only the standalone guide and its digest differ |

The earlier finite-group treatment considered equal-charge pure fermions and a comparison on the full sufficiently large occupied tail. Its conclusion is stronger in that restricted setting. The paper targets a common sublattice for arbitrary compact groups and mixed statistics. The nonabelian doublet calculation is on paper. The diagonal test in Lemma 4.2 also has a formal counterpart.

先前有限群、等荷、纯费米子的论证在其适用范围内比较所有充分大的已占据荷对。本文对更一般的紧群与混合统计比较同一子格上的所有正倍数，不声称得到同样的全尾部结论。关于有效作用量的反例设想没有用作前提。经典算术与文献的归属另见[相关工作](PRIOR.md)。
