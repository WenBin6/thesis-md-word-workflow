# Claude Code Instructions

Use this repository as a portable thesis writing workflow toolkit.

When working on a thesis or dissertation project:

1. Read `SKILL.md` first and follow its source-first workflow.
2. Treat Markdown or other structured source drafts as the source of truth.
3. Do not make final-only edits in generated Word files unless explicitly requested.
4. Do not invent citations, datasets, interviews, experiments, quotations, statistics, DOIs, page numbers, or p-values.
5. Use `references/` only when needed for detailed writing, citation, figure/table, conversion, or audit guidance.
6. Use `scripts/md_to_docx.py` for portable Markdown-to-DOCX conversion when the project has no stronger toolchain.
7. Use `scripts/audit_sources.py` before finalizing source drafts.
8. Use `scripts/audit_docx.py` before claiming a DOCX deliverable is ready.
9. Preserve blind-review anonymity when requested, including document text, metadata, acknowledgements, biographies, file names, and comments/tracked changes.
10. Report changed source files, generated outputs, audit results, and remaining manual checks.

Recommended project layout:

```text
source/
references/
figures/
templates/
outputs/
```

If project-specific scripts or institutional templates exist, prefer them over the bundled baseline scripts, then run equivalent audits.
