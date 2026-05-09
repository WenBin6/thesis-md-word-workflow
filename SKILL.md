---
name: thesis-md-word-workflow
description: Privacy-safe standard workflow for AI-assisted academic thesis production. Use when writing, revising, or auditing a thesis/dissertation from Markdown drafts through literature and citation management, figure/table creation, DOCX/PDF generation, merged Word output, version hygiene, and submission-readiness checks.
---

# Thesis MD Word Workflow

## Core Principle

Use a source-first workflow. The editable truth should live in structured source files, preferably Markdown, not in a final Word file.

For any change to thesis content, citations, figure captions, equations, headings, or structure:

1. Edit the source draft first.
2. Update references and figure/table assets from source.
3. Regenerate the affected output document.
4. Merge outputs into the deliverable document.
5. Run audit checks before claiming the deliverable is current.

Avoid final-only edits in Word unless the user explicitly asks for manual formatting, template compliance, or submission packaging.

## Project Setup

At the start of a thesis project, identify or create these project-local conventions:

- `source_root`: where chapter/section drafts live.
- `reference_root`: where bibliography files or reference databases live.
- `figure_root`: where figure scripts and exported images live.
- `output_root`: where generated DOCX/PDF deliverables live.
- `tools`: scripts for section refresh, merge, figure migration, citation checks, or audits.
- `template`: school/journal DOCX template, if one is required.
- `blind_review`: whether identity and metadata must be removed.

Do not hard-code private paths, names, institutions, datasets, companies, or research sites into the skill. Use placeholders and ask the project to define them.

## Workflow

### 1. Scope The Task

Identify whether the user is asking for:

- chapter drafting or rewriting;
- literature search and reference integration;
- figure/table design or generation;
- equation, caption, or cross-reference maintenance;
- section DOCX/PDF refresh;
- merged deliverable generation;
- school/journal/submission audit;
- blind-review anonymization;
- version cleanup.

Locate the smallest source files needed for the task. For global audits, scan all source drafts and the latest deliverable.

### 2. Draft And Revise Source

Use fast search tools such as `rg` to locate terms, headings, citations, captions, equations, and residual placeholders. Edit source files with precise patches.

Maintain academic standards:

- state the research problem before methods and tools;
- align research questions, theory, method, data, results, and contribution;
- distinguish evidence from interpretation;
- qualify causality according to the research design;
- disclose limitations honestly;
- preserve anonymization when blind review is required.

For writing rules, read `references/writing-and-evidence.md`.

### 3. Manage Literature And Citations

When adding or changing claims based on scholarship:

1. Verify the source quality.
2. Add or update the in-text citation.
3. Add or update the bibliography entry.
4. Check citation style consistency.
5. Confirm every cited source appears in the bibliography and no major bibliography entries are uncited unless intentionally retained.

For detailed citation workflow, read `references/references-and-literature.md`.

### 4. Build Figures And Tables

Plan figures/tables in source before placing them in final output. Each table or figure should have:

- stable numbering or labels;
- clear title/caption;
- nearby body discussion;
- source/note when data, generated output, or adapted material is used;
- reproducible source data or script when practical.

For detailed rules, read `references/figures-and-tables.md`.

### 5. Generate And Merge Deliverables

Use the project’s configured toolchain. Common patterns:

- Markdown sections -> section DOCX/PDF;
- section DOCX/PDF -> chapter output;
- chapters -> merged deliverable;
- template application -> final formatted output;
- figure migration or relinking when generated output loses images.

If a project provides SOP scripts, use them. If not, choose a transparent toolchain such as Pandoc, Quarto, LaTeX, python-docx, or a template-specific converter, and document the commands in the project.

This skill includes basic scripts that work without project-specific tooling:

- `scripts/md_to_docx.py`: convert Markdown files to DOCX. It uses Pandoc when available and falls back to python-docx for basic structure.
- `scripts/audit_sources.py`: scan source drafts for placeholders, identity leakage, AI residue, method mismatch, and overclaims.
- `scripts/audit_docx.py`: inspect DOCX text, headings, tables, media counts, captions, references, and metadata risk patterns.

Use project-specific scripts when they provide stronger formatting or template fidelity. Use the bundled scripts as the portable baseline.

For command patterns, read `references/word-sop-commands.md`.

### 6. Audit Before Completion

Before saying a deliverable is current or ready:

1. Check that no source file is newer than the deliverable.
2. Run `scripts/audit_sources.py` on the source tree unless an equivalent project audit exists.
3. Run `scripts/audit_docx.py` on the deliverable unless an equivalent project audit exists.
4. Confirm figure/table/reference counts.
5. State remaining manual checks, such as table-of-contents update, pagination, template styling, metadata cleanup, appendices, and blind-review packaging.

For audit rules, read `references/audit-checklists.md`.

## Output Discipline

When reporting work:

- name the source files changed;
- name the final deliverable path;
- summarize the substantive changes;
- report audit commands and PASS/FAIL outcomes;
- list remaining manual or high-risk items.

Do not present an intermediate output as final if images dropped, citations desynced, source files are newer than the deliverable, or audits failed.
