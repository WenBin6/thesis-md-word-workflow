# Thesis MD Word Workflow

[English](README.md) | [中文](README.zh-CN.md)

A privacy-safe Codex skill for AI-assisted academic thesis production.

This skill helps a writing agent manage a thesis or dissertation from Markdown source drafts through literature and citation management, figure/table preparation, DOCX generation, submission checks, and version hygiene. It is designed as a **workflow + tools** package: the `SKILL.md` defines the writing discipline, while bundled scripts provide a portable baseline for Markdown-to-Word conversion and thesis audits.

## What This Skill Does

- Enforces a source-first thesis workflow: edit Markdown/source drafts before final Word files.
- Guides academic writing, evidence boundaries, citation integrity, figure/table standards, and blind-review checks.
- Converts Markdown drafts to DOCX using Pandoc when available, with a `python-docx` fallback.
- Audits source drafts for placeholders, AI residue, identity leakage, method mismatch, and overclaiming.
- Audits DOCX deliverables for headings, tables, media counts, captions, references, metadata, and risk patterns.
- Keeps final outputs distinct from intermediate builds.

## What This Skill Does Not Do

- It does not invent sources, data, interviews, experiments, page numbers, DOIs, p-values, or quotations.
- It does not replace human academic judgment, supervisor review, or institutional formatting checks.
- The fallback DOCX converter is intentionally basic. Use Pandoc or a project-specific toolchain for high-fidelity formatting and citation rendering.

## Repository Structure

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

## Installation

### OpenAI Codex / Codex Skills

Copy the whole skill folder into your Codex skills directory:

```text
~/.codex/skills/thesis-md-word-workflow
```

On Windows this is usually:

```text
C:\Users\<username>\.codex\skills\thesis-md-word-workflow
```

You can also keep it in a project-local `skills/` directory if your Codex setup loads project skills.

### Claude Code

Claude Code commonly reads `CLAUDE.md` from the project root. Use one of these options:

1. Copy this repository’s `CLAUDE.md` into your thesis project root.
2. Keep this repository as a toolkit and ask Claude to read `CLAUDE.md` and `SKILL.md`.
3. Symlink or vendor the whole `thesis-md-word-workflow/` folder into your project.

Example prompt:

```text
Use the workflow in CLAUDE.md and SKILL.md to set up my thesis project.
```

### Cursor

Cursor can use modern project rules in `.cursor/rules/` or the legacy `.cursorrules` file. Use one of these options:

1. Copy `.cursor/rules/thesis-md-word-workflow.mdc` into your thesis project’s `.cursor/rules/` directory.
2. If your Cursor setup still uses legacy rules, copy `.cursorrules` into the thesis project root.
3. Keep this folder in your project and ask Cursor to follow `SKILL.md`.

Example prompt:

```text
Follow .cursorrules and SKILL.md. Audit my thesis sources and generate a DOCX draft.
```

### GitHub Copilot

GitHub Copilot Chat can read repository instructions from `.github/copilot-instructions.md`.

Use one of these options:

1. Copy `.github/copilot-instructions.md` into your thesis project repository.
2. Keep this toolkit in the project and ask Copilot to read `SKILL.md`.

Example prompt:

```text
Follow the repository instructions and SKILL.md. Convert my Markdown thesis draft to DOCX and run the audit scripts.
```

### Gemini CLI

Gemini CLI can use `GEMINI.md` as project instructions.

Use one of these options:

1. Copy `GEMINI.md` into your thesis project root.
2. Keep this toolkit in the project and ask Gemini to read `GEMINI.md` and `SKILL.md`.

Example prompt:

```text
Use GEMINI.md and SKILL.md as the workflow. Audit my source drafts for blind-review readiness.
```

### Generic AI Agents

For tools that read `AGENTS.md`, place `AGENTS.md` in the project root or ask the agent to read it explicitly.

For any AI assistant, the most portable prompt is:

```text
Read SKILL.md in thesis-md-word-workflow and follow it as the thesis workflow. Use scripts/ for conversion and audits when needed.
```

## Requirements

Minimum:

- Python 3.9+
- `python-docx`

Install the Python dependency:

```bash
pip install python-docx
```

Recommended:

- Pandoc, for higher-fidelity Markdown-to-DOCX conversion
- A Word reference template, if your school or journal requires specific formatting
- Zotero, BibTeX, CSL, or another citation workflow for serious bibliography management

## Quick Start

Create a simple project layout:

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

Ask Codex:

```text
Use thesis-md-word-workflow to set up a Markdown-first thesis workflow for this project.
```

Or:

```text
Use thesis-md-word-workflow to audit my thesis source drafts and generate a DOCX deliverable.
```

## Command-Line Tools

### Convert Markdown To DOCX

With automatic Pandoc detection:

```bash
python scripts/md_to_docx.py source/chapter-01.md source/chapter-02.md \
  --output outputs/thesis.docx \
  --template templates/thesis-template.docx \
  --bibliography references/references.bib
```

Force the built-in fallback converter:

```bash
python scripts/md_to_docx.py source/chapter-01.md \
  --output outputs/chapter-01.docx \
  --no-pandoc
```

The fallback converter preserves basic structure: headings, paragraphs, lists, simple tables, code blocks, and local images. Use Pandoc for formatted citations and template fidelity.

### Audit Source Drafts

```bash
python scripts/audit_sources.py source/
```

Fail the command if risks are found:

```bash
python scripts/audit_sources.py source/ --fail-on-hit
```

Add custom project-specific scans:

```bash
python scripts/audit_sources.py source/ --pattern "InternalProjectName|ResearchSiteA"
```

### Audit DOCX Deliverables

```bash
python scripts/audit_docx.py outputs/thesis.docx
```

Emit JSON:

```bash
python scripts/audit_docx.py outputs/thesis.docx --json
```

## Example Codex Prompts

Drafting:

```text
Use thesis-md-word-workflow. Help me draft Chapter 1 in source/chapter-01.md from this outline. Keep claims cautious and mark missing citations instead of inventing them.
```

Literature review:

```text
Use thesis-md-word-workflow with an academic research skill. Build a literature review matrix for my topic, then update source/chapter-02.md and references/references.bib.
```

Figure workflow:

```text
Use thesis-md-word-workflow. Create a figure plan for Chapter 3, generate reproducible plotting scripts in figures/, and insert figure captions into the Markdown source.
```

Submission audit:

```text
Use thesis-md-word-workflow. Check whether outputs/thesis.docx is ready for blind review. Report identity leakage, metadata risks, placeholders, missing references, and manual Word checks.
```

## Collaboration With Other Skills

This skill is intended to act as the thesis workflow controller. It can coordinate well with:

- literature search or academic researcher skills;
- academic writing or methodology skills;
- visualization skills such as Matplotlib or scientific-figure workflows;
- DOCX/PDF processing tools;
- browser or web tools for current institutional requirements.

Recommended division of labor:

```text
thesis-md-word-workflow: process, source discipline, audits, deliverable hygiene
academic researcher/writer: literature, argument, methods, scholarly prose
visualization skill: reproducible figures and tables
DOCX/PDF tools: template fidelity, pagination, conversion, packaging
```

## Multi-Platform Entry Points

This repository includes light adapters for several AI coding environments:

| File | Platform | Purpose |
| --- | --- | --- |
| `SKILL.md` | OpenAI Codex / portable skill readers | Core workflow and trigger instructions |
| `agents/openai.yaml` | OpenAI/Codex UI | Optional display metadata and default prompt |
| `CLAUDE.md` | Claude Code | Project instructions Claude can read automatically or by request |
| `.cursor/rules/thesis-md-word-workflow.mdc` | Cursor | Modern Cursor project rule |
| `.cursorrules` | Cursor | Legacy Cursor project rule |
| `.github/copilot-instructions.md` | GitHub Copilot | Repository-level Copilot Chat instructions |
| `GEMINI.md` | Gemini CLI | Project instructions for Gemini CLI |
| `AGENTS.md` | Generic coding agents | Portable agent instructions |
| `scripts/` | All platforms | Executable conversion and audit tools |

## Portability Notes

- `SKILL.md` is the single source of workflow truth. Platform adapter files should stay short and point back to it.
- Keep private research sites, participant names, institutional identifiers, datasets, and local file paths out of the skill package.
- For open-source release, publish the whole folder so users get both the instructions and the scripts.
- Users can copy only the adapter file for their platform, but the scripts and references require the full folder.

The core workflow is intentionally duplicated only lightly across adapter files. `SKILL.md` remains the canonical instruction file.

## `agents/openai.yaml`

`agents/openai.yaml` is optional UI metadata used by Codex/OpenAI environments that display skills in lists, chips, or prompt starters. It is not the main runtime instruction file.

The main trigger and behavior live in:

```text
SKILL.md
```

The `openai.yaml` file typically contains:

- `display_name`: human-readable skill name
- `short_description`: short UI description
- `default_prompt`: suggested starter prompt

You can edit it for presentation without changing the core workflow.

## Validation

Validate the skill structure with the skill creator validator:

```bash
python path/to/skill-creator/scripts/quick_validate.py thesis-md-word-workflow
```

Basic script smoke tests:

```bash
python -m py_compile scripts/md_to_docx.py scripts/audit_sources.py scripts/audit_docx.py
python scripts/audit_sources.py source/
python scripts/md_to_docx.py source/chapter-01.md --output outputs/test.docx --no-pandoc
python scripts/audit_docx.py outputs/test.docx
```

## Privacy Notes

This repository should not include private thesis drafts, identifiable research participants, confidential datasets, school-specific private templates, or internal project documents. Keep this skill generic and project-neutral.

For blind review, always check:

- author and advisor names;
- affiliations and acknowledgements;
- institutional metadata;
- document properties;
- dataset or site identifiers;
- file names and comments/tracked changes.

## License

Choose a license before publishing. MIT is a common default for small workflow/tooling projects, but select the license that fits your intended reuse policy.
