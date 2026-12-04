---
name: bopeng-manuscript-formatting-and-rules
description: >-
  Complete manuscript architecture, Word hard-formatting, scientific editing,
  academic writing, and anti-AI prose skill. Enforces 6,500–7,500-word IMRaD +
  independent Conclusions structure (plus Nature IRD-M end-Methods branch),
  concise Results (1 paragraph default, zero code/acronym/number overload),
  non-uniform Discussion paragraph rhythm, strict Word formatting (Times New
  Roman 12 pt / 18 pt or 10.5 pt / 1.5x presets, Heading 1 & Heading 2
  bold/spacing/alignment, figure & table captions, clean three-line tables with
  1 pt / 0.75 pt borders and no vertical lines, editable OMML equations with
  non-collapsed where clauses, exact units/superscripts/dashes, APA 7 / GB/T 7714
  references, real page breaks, and versioned v01/ outputs), quantified academic
  writing floors, and non-academic/PPT anti-AI rules. Standalone journal Cover
  Letters and blue-black Word Responses to Reviewers are delegated to
  bopeng-coverletter-and-response (while the original response archive remains
  preserved intact inside verbatim_sources/).
---

# BoPeng Full Manuscript Formatting, Writing & Reviewer-Response Skill (Open-Source Edition v1.3)

本技能完整封装了全部 7 项核心规则文件（共 10 个规范文件存放在 `verbatim_sources/`，由 `verbatim_manifest.json` 逐字节锁定核对码；开源发布版已用等价合成示例替换具体项目样例，规则条款与硬下限零删减）以及最新定案的全篇整体结构与字数配比规范（[manuscript_structure_blueprint.md](./references/manuscript_structure_blueprint.md)）。

## 铁律 0：零删减与强制原文加载

1. **禁止私自删减或软化原规则**：`verbatim_sources/` 下的全部 10 个文件是本技能的**唯一权威原文**。本 `SKILL.md` 只负责总控路由、冲突透明标注与硬格式索引，**不得替代原文**。执行具体任务前，必须按下方路由表完整读取对应的原文文件。
2. **禁止静默降级硬约束**：原文件中标明为硬要求、量化下限、必检项或禁令的条款（字体、字号、行距、一二级标题段距、图注表题、三线表、APA 7、前言段数与字数下限、`1) 2) 3)` 编号、讨论小节结构、去 AI 味自检清单，以及在本技能内直接套用 `evidence-rich-response-to-reviewers` 时的 Level A/B/C 密度与行号审计），除非用户当次指令、目标期刊官方指南或下方明确授权的专职技能交接规则覆盖，否则严禁以“简洁”“灵活”为名私自缩水或跳过。
3. **与专职润色及返修信技能的分工**：本技能负责**主动统一论文 Word 排版（FORMAT）**与**按个人母版起草正文**。若用户当次明确要求对已有 `.docx` 只做“不动原稿版式与文献域的纯 Editage 词级润色”，请切换至 `scientific-editage-style`；若用户制作独立的初投信、返修信或蓝黑 Word 审稿回复信，**明确授权转交专职技能 `bopeng-coverletter-and-response`**（该技能默认采用防注水的自适应深度：A 级 6–12 句 + 1–5+ 引文块、B 级 4–8 句 + 1–2 引文块、C 级 2–4 句 + 1 句引文；仅当用户明确要求最高归档密度时，再启用本档案的严格档下限 A 8–15 句 + ≥5 块、B 6–10 句 + ≥3 块、C 3–6 句 + 1 块）。

---

## 一、全部 7 项原始文件清单与强制路由表

执行任何任务前，先按场景确定必须完整读取的原文件（可多选组合）：

| 任务场景 | 必须完整读取的权威原文件（`verbatim_sources/`） | 核心涵盖内容 |
|---|---|---|
| **0. 全篇整体结构、小标题层级、6,500–7,500 词配比与默认定案（v1.3）** | [manuscript_structure_blueprint.md](./references/manuscript_structure_blueprint.md) | 经典 IMRaD + 独立 `5. Conclusions` 一二三级标题树（`2.1/2.1.1`、`3.1`、`4.1–4.5`、`5`）、不含参考文献正文净字数 **6,500–7,500 词**逐章配比、Results 每节默认 1 段（最多 2 段）且 180–350 词（硬上限 420 词）并严禁堆砌数字/字母缩写/AI 内部代号、Discussion 核心节 650–800 词且少分段不均分、英文默认预设 A + APA 7、全文禁英文缩写、方法强制软件/包版本与 `α = 0.05`、中文数字前不空格与单位间加 1 空格 + GB/T 7714、Nature 文末 Methods（IRD-M）分支 |
| **1. 通用论文改稿、术语边界、版本输出与总控** | [paper_rules.md](./verbatim_sources/paper_rules.md)<br>[merge.txt](./verbatim_sources/merge.txt) | 优先级顺序、Core Rules 与 Project Profile 分层、科学内容保护、四类修改权限边界、IMRaD 写作要求、浓度/密度/储量/通量术语红线、单位公式图表文献安全规则、最终 Gate 报告、短命名版本目录 `v01/`、合并冲突记录 |
| **2. 硬格式 Word 排版（12 pt / 固定 18 pt 行距 / 9 pt 三线表预设 + 储量叙事示例）** | [manuscript_style_rules.md](./verbatim_sources/manuscript_style_rules.md) | Letter 纸张与页边距（上下 72 pt、左右 90 pt）、正文 12 pt 固定 18 pt 行距与首行缩进 18 pt、图注表题 10.5 pt 18 pt 行距、表内 9 pt 三线表、一级标题 12 pt 加粗（段前 12 pt 段后 6 pt）、二级标题 12 pt 加粗（段前 6 pt 段后 3 pt）、页序与分节、区域碳氮储量合成示例与公式、16 章终检清单 |
| **3. APA 7 参考文献体例 + 10.5 pt 五号 / 1.5 倍行距排版与精细 Word 核查** | [Codex_Paper_Editing_Rules_APA7_v1.md](./verbatim_sources/Codex_Paper_Editing_Rules_APA7_v1.md) | Times New Roman 五号 10.5 pt / 1.5 倍行距 / 段前段后 0 pt、默认页序与硬分页、一二级 Word 样式 `Heading 1`/`Heading 2`、连字符/短连接号/真负号/乘号/上标负指数、可编辑 Word 公式与 `where` 行防粘连、图注表题与表格对齐/防竖切词/宽表 5 步处理、Highlights、Abbreviations、Title page、Declarations、完整 APA 7 文内与文末规则、拉丁双名斜体、4 项检索自检与视觉终检 |
| **4. 个人学术写作量化母版（中英文通用）** | [个人学术写作规则-完整版.md](./verbatim_sources/个人学术写作规则-完整版.md) | 摘要一段四句式（中文 200–300 字 / 英文 150–250 词）、前言 4–5 段逐段最低字数与第 1 段 ≥6 句、历史评价段 ≥3 处并引禁流水账、科学问题半角 `1) 2) 3)`、碎段禁令（<100 字 / 80 词必合并或扩写）、方法数据集成小节与公式后 ≤25 字人话解释、结果按图一段三段式与禁解释、讨论 4–5 观点句小节每节 3±1 长段、英文去 AI 味（禁 em dash、从句 ≤15 词、连 3 长句接 ≤10 词短句、被动 ≤20%）、中文去 AI 味（禁引号、单句 ≤45 字、去翻译腔）、第九章全局标点与统计符号斜体、第十章输出前自检清单 |
| **5. 非学术通用写作与中文 PPT 文案去 AI 味** | [去AI味写作规则.md](./verbatim_sources/去AI味写作规则.md) | 通用句长呼吸感与套话禁令、英文专项（禁 em dash、从句 ≤15 词、主动语态、非学术允许 contractions）、中文与 PPT 专项（禁中文引号、单句 ≤45 字、标题必须 ≤20 字观点句、每页正文 ≤5 行每行 ≤15 字、禁用黑话）、输出前 6 项自检 |
| **6. 证据型审稿人逐点回复信原件档案（独立投稿信与蓝黑 Word 返修信默认转交 `bopeng-coverletter-and-response`）** | [evidence-rich-response-to-reviewers/SKILL.md](./verbatim_sources/evidence-rich-response-to-reviewers/SKILL.md)<br>[writing-standard.md](./verbatim_sources/evidence-rich-response-to-reviewers/references/writing-standard.md)<br>[word-production-and-qa.md](./verbatim_sources/evidence-rich-response-to-reviewers/references/word-production-and-qa.md) | 原件逐字留档；日常独立制作初投信、返修信与蓝黑 Word 审稿回复信请直接调用 `bopeng-coverletter-and-response`（内含行号提取回填、OOXML 构建器与双模审计，且完整兼容本档案的严格档下限：A 级 8–15 句 + ≥5 引文块、B 级 6–10 句 + ≥3 引文块、C 级 3–6 句 + 1 引文块，以及三线表 1 pt / 0.75 pt 硬规格） |

---

## 二、冲突优先级与两套硬排版预设（原样保留，不擅自裁撤）

### 优先级顺序（来自 `paper_rules.md`）

1. 用户当次任务的明确指令；
2. 目标期刊官方 Guide for Authors 或官方模板（不得编造，未核实时注明为默认规则）；
3. 当前稿件的 Project Profile；
4. 本技能 `verbatim_sources/` 中的硬规则；
5. 一般学术写作与排版惯例。

### 原目录两套 Word 硬格式预设的透明对照与默认定案

原目录里的 `manuscript_style_rules.md`（2026-06-30）和 `Codex_Paper_Editing_Rules_APA7_v1.md`（2026-06-20）均包含具体字号与行距硬参数，**两套原文全量保留**。按用户最新拍板的默认分工（详见 `references/manuscript_structure_blueprint.md`）：

- **英文投稿日常默认 = 预设 A（`style_12pt`）+ 预设 B 的原生 Word 标题样式与 APA 7 参考文献规则**：无期刊模板时直接按此执行（正文 12 pt / 固定 18 pt 行距 / 表内 9 pt 三线表），无需每次重复询问。
- **中文稿或紧凑内部审阅稿 = 可选预设 B（`apa7_10_5pt`）**：正文 10.5 pt 五号 / 1.5 倍行距 / 表内尽量 10.5 pt，中文参考文献默认 GB/T 7714。

| 排版维度 | 预设 A：`manuscript_style_rules.md`（06-30 硬版式） | 预设 B：`Codex_Paper_Editing_Rules_APA7_v1.md`（06-20 APA7 硬版式） |
|---|---|---|
| **纸张与页边距** | Letter；上 72 pt、下 72 pt、左 90 pt、右 90 pt | 按目标期刊或常规标准页边距 |
| **全局字体与颜色** | 全篇 Times New Roman，纯黑色，禁用 Calibri、蓝色文字、底纹、文本框、艺术字 | 全篇 Times New Roman，纯黑色，禁用彩色文字、蓝色图注、底纹标题、文本框、艺术字 |
| **正文** | **12 pt**，常规不加粗，**固定 18 pt 行距**，段前 0 pt、段后 0 pt；自 Introduction 起**首行缩进约 18 pt**；段间无多余空行 | **五号 / 10.5 pt**，常规，**1.5 倍行距**，段前 0 pt、段后 0 pt；左对齐或两端对齐统一；正文首行缩进保持一致 |
| **一级标题** | Times New Roman，**12 pt 加粗**，黑色，左对齐，无首行缩进，**段前 12 pt、段后 6 pt**（如 `1. Introduction`） | Word `Heading 1` 样式，Times New Roman，黑色，加粗，左对齐，无首行缩进，不居中不着色，禁页尾孤立标题（`1.`、`2.`） |
| **二级标题** | Times New Roman，**12 pt 加粗**，黑色，左对齐，无首行缩进，**段前 6 pt、段后 3 pt**（如 `2.1 Study area`） | Word `Heading 2` 样式，Times New Roman，黑色，加粗或常规统一，左对齐，无首行缩进（`2.1`、`2.2`） |
| **三级标题** | 尽量避免；确需使用时 Times New Roman 12 pt 加粗或斜体，避免碎片化 | 保持编号一致、左对齐、无首行缩进 |
| **图注与表题** | Times New Roman，**10.5 pt**，黑色，常规（`Figure X.` / `Table X.` 可按要求加粗），无首行缩进，段前 0 pt、段后 0 pt，**18 pt 行距** | 图注在**图下**、表题在**表上**；Times New Roman **10.5 pt（五号）**，黑色，左对齐，无首行缩进，禁居中长图注、禁蓝色/超链接样式、禁套用标题样式 |
| **图中文字与图片** | 按首次提及排序；图内图例、轴标、单位、子图编号与正文图注严格一致；储量图不得写成浓度措辞 | 图片居中保持纵横比，禁拉伸与有损压缩；高分辨率，**图内文字在 PDF 预览下必须清晰可读**；未经授权不得改色、重绘、裁切或改标签 |
| **表格与三线表** | 表内 Times New Roman **9 pt** 黑色常规（表头可按需加粗），禁彩色文字与多余竖线，优先干净三线表，表注在表下；表头带单位、有效数字统一 | 表格对象居中，表内尽量 **10.5 pt**（放不下才略缩）；文字左对齐、数字按小数点对齐（或统一居中/右对齐），禁全部居中、禁底纹与竖向断词（如 `Tre / atm / ent`）；宽表按“横页 → 微调字号 → 缩表头 → 移表注”处理；表注在表下左对齐无首行缩进 |
| **三线表边框硬规格** | 承接 `evidence-rich-response-to-reviewers/references/word-production-and-qa.md`：**顶线与底线 1 pt、表头分隔线 0.75 pt、无竖线、无表体内部横线、白底、粗体表头**（返修信表格强制执行；正文三线表在期刊无特殊线宽要求时亦采用该规格） | 同左（若期刊有更细线宽规定则按期刊） |
| **参考文献** | Times New Roman 黑色，**悬挂缩进**，无首行缩进，段前 0 pt、段后 0 pt，页码短连接号 `–`，严禁合并两条文献、严禁编造或静默删改 | 默认 **APA 7**（期刊优先）：悬挂缩进，每条独立段落，文章标题句首大写，期刊名与卷号斜体，期号括号正体，页码短连接号 `–`，DOI 用 `https://doi.org/...`，超 20 位作者列前 19 位 + `...` + 末位作者且禁用 `et al.` |
| **默认分页顺序** | Title page（独立页）→ Abstract & Keywords（独立页）→ Abbreviations（独立新页）→ Main text（`1. Introduction` 起）→ Declarations → References（真实 Word 分页符，禁连续回车） | Title page（独立页）→ Abbreviations（独立新页）→ Abstract & Keywords（独立新页）→ Highlights（如需，独立新页）→ `1. Introduction` 顶格起主文 → Declarations → References → Captions / Tables / Figures（按期刊） |

> **合并稿 `paper_rules.md` 协调说明**：若使用合并稿口径，正文默认 Times New Roman 黑色 10.5–12 pt、1.5 倍或固定 18 pt 行距，并把区域碳氮储量示例与 12 pt / 9 pt 等作为示例项目配置；但在主动执行硬排版时，仍以用户选定的预设 A、预设 B 或期刊模板落地，不得留糊涂账。

---

## 三、所有子规则的硬红线速查（完整条款仍以原文件为准）

1. **公式与单位符号硬规范**（详见 `Codex_Paper_Editing_Rules_APA7_v1.md` §5–§7 & `paper_rules.md` §16–§17）：
   - 公式必须为可编辑 Word 公式（OMML / MathType），独立居中行，核心分数用上下分式，严禁截图公式；`where` 变量说明另起一行顶格无缩进，严禁出现 `whereBDis`、`Mdis`、`andVis`、`XTis`、`XCis`、`SDpis` 等粘连字符。
   - 区间与配对用短连接号 `–`（`0–10 cm`、`2023–2024`、`carbon–nitrogen coupling`），复合修饰用连字符 `-`（`root-zone recovery`），负值与减号用真负号 `−`（`−0.74`），乘号用 `×`（`4 m × 5 m`，禁字母 `x`），单位指数用真上标或 Unicode 上标（`Mg m⁻³`、`g kg⁻¹`、`kg C m⁻²`，禁 `m-2`、`kg-1`、`m ³⁻`），数字与单位空 1 格。
   - 生物拉丁双名斜体且属名大写、种加词小写；普通名、处理缩写、土壤变量、期刊名（正文内）不斜体。
2. **科学内容与术语护栏**（详见 `paper_rules.md` §6, §15 & `Codex_Paper_Editing_Rules_APA7_v1.md` §16）：
   - 未经用户明确授权或提供核验数据，不得改动数值、p 值、方向、显著性、不确定性区间、样本量、处理名、排名、图表编号、表格数值、引文元数据与结论强度。
   - 严格区分 `concentration`、`content`、`density`、`stock`、`pool`、`storage`、`sequestration`、`rate`、`flux`；严禁把相关性写成因果，严禁把浓度结果写成储量增加。
3. **个人学术写作硬结构与去 AI 味**（详见 `references/manuscript_structure_blueprint.md`、`个人学术写作规则-完整版.md` 与 `去AI味写作规则.md`）：
   - 全篇小标题层级、字数配比、独立 `5. Conclusions`、Discussion 少分段且长短错落不均分、以及 Nature 文末 Methods 分支以 `references/manuscript_structure_blueprint.md` 为准；交付任何学术章节前，**必须逐项过完 `个人学术写作规则-完整版.md` 第十章全部 16 条自检项**（其中讨论段数与结论节按新结构规范执行）；交付非学术/PPT 文案前，**必须过完 `去AI味写作规则.md` 第四章全部 6 条自检项**。
   - 保留原文件中的全部量化硬下限与【待你确认】标记，未经用户明示“破例”，不得私自缩水。
4. **证据型返修信分工与原件留档**（详见 `verbatim_sources/evidence-rich-response-to-reviewers/` 全部文件）：
   - 独立制作初投信、返修 Cover Letter 与蓝黑 Word 审稿回复信时，优先交由专职技能 `bopeng-coverletter-and-response` 执行；当用户明确要求严格归档密度时，按本档案下限执行（A 级 8–15 句 + ≥5 引文块、B 级 6–10 句 + ≥3 引文块、C 级 3–6 句 + 1 引文块），审稿意见 100% 原字保留，所有引文块与连续行号来自终稿纯净版的真实 Word 渲染，三线表保持 1 pt / 0.75 pt 边框且修订与批注数为 0。
5. **版本输出与不覆盖原则**（详见 `paper_rules.md` §23–§24）：
   - 绝不覆盖原文件或旧版本文件夹；重大改稿统一输出至递增版本文件夹：
     ```text
     v01/
       clean.docx
       track.docx
       proof.pdf
       gate.txt
       log.txt
     ```
   - 禁用 `final_final2.docx` 等混乱命名；未经实际 Word/PDF 逐页视觉核查，绝不得宣称 `READY` 或 `submission-ready`。

---

## 四、配套校验脚本（零第三方依赖，纯 Python 标准库）

1. **校验 10 个原文件是否一字未删、逐字节完整**：
   ```bash
   python scripts/verify_verbatim_integrity.py
   ```
2. **对 `.docx` 文稿（或 `.md`/`.txt` 初稿）执行硬格式与全篇结构自动体检**（默认 `style_12pt` 预设 A + IMRaD 结构检查，亦支持 `apa7_10_5pt`、`response_letter`、`--mode nature`、`--no-structure`）：
   ```bash
   python scripts/audit_docx_hard_format.py manuscript.docx --preset style_12pt
   python scripts/audit_docx_hard_format.py manuscript.docx --preset style_12pt --mode nature
   python scripts/audit_docx_hard_format.py manuscript.docx --preset apa7_10_5pt
   python scripts/audit_docx_hard_format.py response.docx --preset response_letter
   python scripts/audit_docx_hard_format.py draft.md --mode imrad
   ```
   检查项覆盖：
   - **硬格式检查（`.docx`）**：非 Times New Roman 字体、意外彩色文字、正文与一二级标题字号/行距/段前段后/缩进、连续空段伪分页、表格竖线/底纹/字号及三线表边框磅值（1 pt / 0.75 pt）、破损单位指数（`m-2` / `kg-1` / `m ³⁻`）、范围连字符（`0-100`）、粘连公式说明（`whereBDis` 等）以及未解决占位符（`TBD` / `AUTHOR` / `[ ]`）。
   - **结构与语言节奏检查（`.docx` / `.md` / `.txt`）**：IMRaD + 独立 `5. Conclusions` 完整性、不含参考文献的正文净字数（目标 6,500–7,500 词）与逐章字数报表、Results 单节默认 1 段（最多 2 段）与硬上限（≤ 420 词）、Results 单句数字堆砌（≥ 4 个数据数字）与缩写堆砌（≥ 5 个大写缩写）检测、全文 AI 内部代号与下划线变量串硬拦截、Discussion 单节上限（≤ 850 词）与同小节多段长度均分检测（反 AI 机械均分）、碎段禁令（英文 < 80 词 / 中文 < 100 字）、英文学术正文缩写禁令（`don't` / `it's` 等），以及中文稿数字前不空格、数字与单位间加 1 空格检查。
