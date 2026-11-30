# BoPeng Manuscript Formatting, Writing & Reviewer-Response Skill (v1.3)

> 一套把**全篇论文结构与字数配比、Word 硬排版与三线表、中英文去 AI 味写作规范、证据型 Word 审稿回复信**以及**零第三方依赖自动体检脚本**打包在一起的 Agent Skill（兼容 Antigravity、Codex、Claude Code）。
>
> *All-in-one academic manuscript architecture, strict Word OOXML formatting, anti-AI drafting discipline, evidence-rich Word reviewer-response workflow, and zero-dependency Python automated quality gates.*

---

## 核心解决什么问题

AI 写论文、改排版、写返修信最常见的四类翻车，本技能全部通过硬规则文件 + 可执行 Python 脚本锁死：

1. **全篇结构与篇幅失控**：定死经典 IMRaD + 独立 `5. Conclusions` 一二三级标题树与 **6,500–7,500 词正文净字数配比**（不含参考文献），同时内置投 Nature 系列期刊时的文末 Methods（IRD-M）体例分支。
2. **Results 膨胀与代号堆砌、Discussion 机械均分**：硬性收敛 Results（每节默认 1 段、最多 2 段，180–350 词、硬上限 420 词，拦住单句 4+ 数据数字、5+ 大写缩写和任何下划线变量串或 `OptionB`/`Model A` 内部代号）；Discussion 按轻重拉档（核心节 650–800 词、次要节 400–550 词），要求少分段且段落长短错落不均分（自动拦截 AI 均分段落）。
3. **Word 版式错乱与三线表不规范**：英文投稿默认 **预设 A（Times New Roman 12 pt、固定 18 pt 行距、9 pt 三线表 + 原生 `Heading 1`/`Heading 2` + APA 7）**，中文或紧凑稿提供 **预设 B（10.5 pt 五号、1.5 倍行距 + GB/T 7714，数字前不空格、数字与单位间加 1 空格）**；强制三线表顶底线 1 pt、表头线 0.75 pt、无竖线无底纹、可编辑 OMML 公式、真上标与短连接号，并按 `v01/` 版本目录输出不覆盖原稿。
4. **审稿回复信敷衍或行号对不上**：内嵌完整证据型 Word 返修信规范，强制 100% 原字保留审稿意见、基于终稿真实 Word 渲染核对连续行号、逐字引文与三线表规范，终稿修订与批注必须清零。

---

## 仓库结构

- [SKILL.md](./SKILL.md)：总控路由、默认预设分工与红线索引
- [references/manuscript_structure_blueprint.md](./references/manuscript_structure_blueprint.md)：全篇标题树、6,500–7,500 词正文配比、Results 收敛红线、Discussion 反 AI 段落节奏、默认排版与语言细则、Nature IRD-M 分支
- `verbatim_sources/`：完整规则原文包（共 10 个规范文件，开源版以通用合成示例替代具体研究样例，规则条款与量化下限零删减）
  - `paper_rules.md` & `merge.txt`：Core Rules 与 Project Profile 分层、术语红线、四类改稿权限与 `v01/` 版本输出
  - `manuscript_style_rules.md`：预设 A（12 pt / 固定 18 pt / 9 pt 三线表）硬版式规范
  - `Codex_Paper_Editing_Rules_APA7_v1.md`：预设 B（10.5 pt 五号 / 1.5 倍行距）与完整 APA 7、OMML 公式、宽表处理细则
  - `个人学术写作规则-完整版.md`：前言 4–5 段下限、综合并引、`1) 2) 3)` 科学问题、中英文去 AI 味清单
  - `去AI味写作规则.md`：非学术写作与中文 PPT 文案去 AI 味清单
  - `evidence-rich-response-to-reviewers/`：证据型 Word 审稿回复信完整规范与 QA 审计清单
- [scripts/audit_docx_hard_format.py](./scripts/audit_docx_hard_format.py)：纯 Python 标准库 `.docx` / `.md` / `.txt` 硬格式与全篇结构自动体检脚本
- [scripts/verify_verbatim_integrity.py](./scripts/verify_verbatim_integrity.py)：校验 `verbatim_sources/` 与 `verbatim_manifest.json` 逐字节完整及 `SKILL.md` 相对链接有效
- [tests/test_auditor.py](./tests/test_auditor.py)：零依赖自动化自测套件（覆盖合规稿、11 类缺陷拦截、中文空格校验）

---

## 安装与使用

### 1. 安装到 Agent 技能目录

克隆本仓库到你的 Agent 技能目录即可（无需 `pip install` 任何第三方依赖，仅需 **Python 3.10+**）：

```bash
# Antigravity
git clone https://github.com/PENGBOMR/bopeng-manuscript-formatting-and-rules.git ~/.gemini/config/skills/bopeng-manuscript-formatting-and-rules

# Codex CLI
git clone https://github.com/PENGBOMR/bopeng-manuscript-formatting-and-rules.git ~/.codex/skills/bopeng-manuscript-formatting-and-rules
```

### 2. 对话里直接调用的参考指令

**起草论文或章节：**
```text
请启用 bopeng-manuscript-formatting-and-rules 技能，先读取 references/manuscript_structure_blueprint.md 和 verbatim_sources/个人学术写作规则-完整版.md，按 6,500–7,500 词正文净字数配比、Results 默认 1 段且禁堆数字/缩写/内部代号、Discussion 少分段长短错落不均分、独立 5. Conclusions、全文禁英文缩写的规则帮我起草【整篇或具体章节】，完成后运行 scripts/audit_docx_hard_format.py 输出结构与格式体检报告。
```

**已有 Word 稿件硬排版与体检：**
```text
请启用 bopeng-manuscript-formatting-and-rules 技能，按英文默认预设 A（12 pt、18 pt 行距、9 pt 三线表、APA 7）整理【manuscript.docx】，不要覆盖原文件，输出至新版本目录 v01/，修改前后均运行 scripts/audit_docx_hard_format.py 核查。
```

### 3. 直接运行自动体检脚本

```bash
# 英文 IMRaD 稿件（默认预设 A + 全篇结构/段落节奏/代码与缩写红线）
python scripts/audit_docx_hard_format.py manuscript.docx --preset style_12pt

# 投 Nature 系列（文末 Methods 体例）
python scripts/audit_docx_hard_format.py manuscript.docx --preset style_12pt --mode nature

# 中文稿或紧凑版（预设 B + 中文数字单位空格校验）
python scripts/audit_docx_hard_format.py manuscript_zh.docx --preset apa7_10_5pt --lang zh

# 审稿人回复信 Word 校验（三线表 1 pt/0.75 pt + 0 修订 0 批注）
python scripts/audit_docx_hard_format.py response.docx --preset response_letter

# 纯 Markdown / 文本初稿结构与红线体检
python scripts/audit_docx_hard_format.py draft.md --mode imrad
```

---

## 与同系列技能的分工

| 技能仓库 | 职责边界 |
|---|---|
| **`bopeng-manuscript-formatting-and-rules`**（本仓库） | 全篇结构规划、按个人硬规范起草、**主动统一 Word 硬排版与三线表**、证据型 Word 审稿回复信 |
| [`human-plain-scientific-writing`](https://github.com/PENGBOMR/human-plain-scientific-writing) | 已成稿英文论文平实化改写，严格锁死各章字数（±5%）、不动原版式与 Zotero/EndNote 引文域、保留词级修订痕迹 |
| [`scientific-editage-style`](https://github.com/PENGBOMR/scientific-editage-style) | 已成稿 `.docx` 投稿前纯 Editage 词级机械语法与惯用语润色（不动原版式与引文域） |

---

## 本地自检

```bash
python scripts/verify_verbatim_integrity.py
python tests/test_auditor.py
```

## License

[MIT](./LICENSE) © 2026 PENGBOMR
