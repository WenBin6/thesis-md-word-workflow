# Thesis MD Word Workflow

[English](README.md) | [中文](README.zh-CN.md)

一个面向 AI 辅助学术论文写作的、隐私安全的 Codex skill。

这个 skill 用于帮助写作代理管理论文/学位论文从 Markdown 源稿到最终 Word 交付物的全过程，包括文献与引用管理、图表准备、DOCX 生成、提交前检查和版本整理。它是一个**流程 + 工具**型 skill：`SKILL.md` 定义论文生产纪律，`scripts/` 提供可移植的 Markdown 转 Word 和审查工具。

## 功能

- 强制执行源稿优先的论文工作流：先改 Markdown/source，再生成 Word。
- 约束学术写作、证据边界、引用完整性、图表标准和盲审检查。
- 将 Markdown 草稿转换为 DOCX：优先使用 Pandoc，无 Pandoc 时使用 `python-docx` 基础转换。
- 审查源稿中的 TODO、占位符、AI 痕迹、身份泄露、方法错配和过强因果表述。
- 审查 DOCX 中的标题、表格、媒体数量、图表题、参考文献、元数据和风险词。
- 区分最终交付物和中间构建文件，避免版本目录混乱。

## 不做什么

- 不编造文献、数据、访谈、实验、页码、DOI、p 值或直接引语。
- 不替代导师审阅、人工学术判断或学校/期刊的正式格式检查。
- 内置 DOCX fallback 转换器只提供基础转换。若需要高保真格式和引文渲染，请使用 Pandoc 或项目专用工具链。

## 目录结构

```text
thesis-md-word-workflow/
├── .cursor/
│   └── rules/
│       └── thesis-md-word-workflow.mdc
├── .github/
│   └── copilot-instructions.md
├── .gitignore
├── AGENTS.md
├── CLAUDE.md
├── GEMINI.md
├── .cursorrules
├── README.md
├── README.zh-CN.md
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── audit-checklists.md
│   ├── figures-and-tables.md
│   ├── references-and-literature.md
│   ├── word-sop-commands.md
│   └── writing-and-evidence.md
└── scripts/
    ├── audit_docx.py
    ├── audit_sources.py
    └── md_to_docx.py
```

## 安装

### OpenAI Codex / Codex Skills

将整个 skill 目录复制到 Codex skills 目录：

```text
~/.codex/skills/thesis-md-word-workflow
```

Windows 通常是：

```text
C:\Users\<username>\.codex\skills\thesis-md-word-workflow
```

如果你的 Codex 环境支持项目级 skills，也可以放在项目本地的 `skills/` 目录中。

### Claude Code

Claude Code 通常会读取项目根目录中的 `CLAUDE.md`。你可以选择：

1. 将本仓库的 `CLAUDE.md` 复制到论文项目根目录。
2. 保留本仓库作为工具包，并要求 Claude 阅读 `CLAUDE.md` 和 `SKILL.md`。
3. 将整个 `thesis-md-word-workflow/` 目录复制或软链接到论文项目中。

示例 prompt：

```text
Use the workflow in CLAUDE.md and SKILL.md to set up my thesis project.
```

### Cursor

Cursor 可以使用现代 `.cursor/rules/` 项目规则，也可以使用旧版 `.cursorrules`。你可以选择：

1. 将 `.cursor/rules/thesis-md-word-workflow.mdc` 复制到论文项目的 `.cursor/rules/` 目录中。
2. 如果你的 Cursor 环境仍使用旧版规则，将 `.cursorrules` 复制到论文项目根目录。
3. 将本目录保留在项目中，并要求 Cursor 遵循 `SKILL.md`。

示例 prompt：

```text
Follow .cursorrules and SKILL.md. Audit my thesis sources and generate a DOCX draft.
```

### GitHub Copilot

GitHub Copilot Chat 可以读取仓库中的 `.github/copilot-instructions.md`。

你可以选择：

1. 将 `.github/copilot-instructions.md` 复制到论文项目仓库。
2. 将本工具包保留在项目中，并要求 Copilot 阅读 `SKILL.md`。

示例 prompt：

```text
Follow the repository instructions and SKILL.md. Convert my Markdown thesis draft to DOCX and run the audit scripts.
```

### Gemini CLI

Gemini CLI 可以使用 `GEMINI.md` 作为项目说明。

你可以选择：

1. 将 `GEMINI.md` 复制到论文项目根目录。
2. 将本工具包保留在项目中，并要求 Gemini 阅读 `GEMINI.md` 和 `SKILL.md`。

示例 prompt：

```text
Use GEMINI.md and SKILL.md as the workflow. Audit my source drafts for blind-review readiness.
```

### 通用 AI Agent

对于会读取 `AGENTS.md` 的工具，可以将 `AGENTS.md` 放到项目根目录，或明确要求 agent 阅读它。

对任何 AI 助手，最通用的提示是：

```text
Read SKILL.md in thesis-md-word-workflow and follow it as the thesis workflow. Use scripts/ for conversion and audits when needed.
```

## 依赖

最低要求：

- Python 3.9+
- `python-docx`

安装 Python 依赖：

```bash
pip install python-docx
```

推荐安装：

- Pandoc：用于更高质量的 Markdown 到 DOCX 转换
- Word reference template：学校或期刊要求固定格式时使用
- Zotero、BibTeX、CSL 或其他文献管理流程

## 快速开始

创建一个简单论文项目结构：

```text
my-thesis/
├── source/
│   ├── chapter-01.md
│   └── chapter-02.md
├── references/
│   └── references.bib
├── figures/
├── templates/
│   └── thesis-template.docx
└── outputs/
```

然后对 Codex 说：

```text
Use thesis-md-word-workflow to set up a Markdown-first thesis workflow for this project.
```

或：

```text
Use thesis-md-word-workflow to audit my thesis source drafts and generate a DOCX deliverable.
```

## 命令行工具

### Markdown 转 DOCX

自动检测 Pandoc：

```bash
python scripts/md_to_docx.py source/chapter-01.md source/chapter-02.md \
  --output outputs/thesis.docx \
  --template templates/thesis-template.docx \
  --bibliography references/references.bib
```

强制使用内置 fallback 转换器：

```bash
python scripts/md_to_docx.py source/chapter-01.md \
  --output outputs/chapter-01.docx \
  --no-pandoc
```

fallback 转换器支持基础结构：标题、段落、列表、简单表格、代码块和本地图片。若需要格式化引文和模板保真，请使用 Pandoc。

### 审查源稿

```bash
python scripts/audit_sources.py source/
```

发现风险时返回非零退出码：

```bash
python scripts/audit_sources.py source/ --fail-on-hit
```

添加项目自定义扫描词：

```bash
python scripts/audit_sources.py source/ --pattern "InternalProjectName|ResearchSiteA"
```

### 审查 DOCX

```bash
python scripts/audit_docx.py outputs/thesis.docx
```

输出 JSON：

```bash
python scripts/audit_docx.py outputs/thesis.docx --json
```

## Codex Prompt 示例

起草章节：

```text
Use thesis-md-word-workflow. Help me draft Chapter 1 in source/chapter-01.md from this outline. Keep claims cautious and mark missing citations instead of inventing them.
```

文献综述：

```text
Use thesis-md-word-workflow with an academic research skill. Build a literature review matrix for my topic, then update source/chapter-02.md and references/references.bib.
```

图表工作流：

```text
Use thesis-md-word-workflow. Create a figure plan for Chapter 3, generate reproducible plotting scripts in figures/, and insert figure captions into the Markdown source.
```

提交前审查：

```text
Use thesis-md-word-workflow. Check whether outputs/thesis.docx is ready for blind review. Report identity leakage, metadata risks, placeholders, missing references, and manual Word checks.
```

## 与其他 Skill 协作

这个 skill 适合作为论文工作流总控，可以与以下能力协作：

- 文献搜索或 academic researcher skill
- 学术写作或研究方法 skill
- Matplotlib、scientific visualization 等图表 skill
- DOCX/PDF 处理工具
- 浏览器或 Web 工具，用于查询最新学校/期刊要求

推荐分工：

```text
thesis-md-word-workflow：流程、源稿纪律、审查、交付物卫生
academic researcher/writer：文献、论证、方法、学术表达
visualization skill：可复现图表
DOCX/PDF tools：模板保真、分页、转换、提交包
```

## 多平台入口文件

本仓库包含多个轻量适配文件，用于支持不同 AI 编程环境：

| 文件 | 平台 | 作用 |
| --- | --- | --- |
| `SKILL.md` | OpenAI Codex / 通用 skill reader | 核心工作流与触发说明 |
| `agents/openai.yaml` | OpenAI/Codex UI | 可选展示元数据和默认 prompt |
| `CLAUDE.md` | Claude Code | Claude 可自动读取或按需读取的项目说明 |
| `.cursor/rules/thesis-md-word-workflow.mdc` | Cursor | 现代 Cursor 项目规则 |
| `.cursorrules` | Cursor | 旧版 Cursor 项目规则 |
| `.github/copilot-instructions.md` | GitHub Copilot | Copilot Chat 仓库级说明 |
| `GEMINI.md` | Gemini CLI | Gemini CLI 项目说明 |
| `AGENTS.md` | 通用 coding agents | 可移植 agent 指令 |
| `scripts/` | 所有平台 | 可执行转换和审查工具 |

## 可移植性说明

- `SKILL.md` 是唯一的核心流程来源。各平台适配文件应保持简短，并指向 `SKILL.md`。
- 不要在 skill 包中写入私人研究场域、受访者姓名、机构标识、数据集名称或本地绝对路径。
- 开源发布时建议发布整个目录，这样用户可以同时获得流程说明、参考文件和脚本工具。
- 用户可以只复制对应平台的入口文件，但若要使用转换和审查脚本，需要保留完整目录。

这些适配文件只做轻量重复。`SKILL.md` 仍然是核心指令文件。

## `agents/openai.yaml`

`agents/openai.yaml` 是可选的 UI 元数据文件，用于支持 Codex/OpenAI 环境在 skill 列表、按钮、提示入口中展示该 skill。它不是主要运行指令文件。

真正决定 skill 行为的是：

```text
SKILL.md
```

`openai.yaml` 通常包含：

- `display_name`：界面显示名称
- `short_description`：短描述
- `default_prompt`：默认启动提示词

如果你只是通过命令行或手工复制使用这个 skill，`agents/openai.yaml` 不是必需文件；如果希望它在 Codex/OpenAI UI 中更友好地展示，建议保留。

## 验证

使用 skill creator 的校验脚本：

```bash
python path/to/skill-creator/scripts/quick_validate.py thesis-md-word-workflow
```

基础脚本烟测：

```bash
python -m py_compile scripts/md_to_docx.py scripts/audit_sources.py scripts/audit_docx.py
python scripts/audit_sources.py source/
python scripts/md_to_docx.py source/chapter-01.md --output outputs/test.docx --no-pandoc
python scripts/audit_docx.py outputs/test.docx
```

## 隐私说明

本仓库不应包含私人论文草稿、可识别研究参与者、涉密数据集、学校私有模板或内部项目文件。请保持 skill 通用、项目中立。

盲审前务必检查：

- 作者和导师姓名
- 单位和致谢
- 机构元数据
- 文档属性
- 数据集或研究地点标识
- 文件名、批注和修订痕迹

## License

发布前请选择开源许可证。MIT 是小型工作流/工具项目的常见默认选择，但应根据你的复用政策自行决定。
