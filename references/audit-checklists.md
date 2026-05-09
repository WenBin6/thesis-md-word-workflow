# Audit Checklists

## Structural Checks

Verify:

- heading hierarchy is complete and consistent;
- no raw equation syntax remains when Word equations are required;
- figure/table captions are present and not duplicated unintentionally;
- cross-references resolve or are easy to update in Word/LaTeX;
- bibliography is present;
- citations and bibliography are synchronized;
- media files are present and not duplicated unexpectedly;
- generated output can be opened by the target application.

Bundled tool:

```powershell
python "<skill-root>/scripts/audit_docx.py" "<output-root>/<final-docx>"
```

## Content Checks

Scan source and deliverable for:

- placeholders: `TODO`, `TBD`, `placeholder`, `insert citation`, `needs source`;
- AI/process residue: `as an AI`, `draft note`, `rewrite this`, `source needed`;
- identity leakage in blind-review projects;
- method mismatch, e.g. calling a quasi-experiment a randomized experiment;
- causal overclaiming beyond the research design;
- unsupported claims, statistics, or quotations.

Interpret hits in context. Some phrases are acceptable in limitation sections, for example “not a randomized experiment” or “not causal evidence.”

Bundled tools:

```powershell
python "<skill-root>/scripts/audit_sources.py" "<source-root>"
python "<skill-root>/scripts/audit_docx.py" "<output-root>/<final-docx>"
```

## Submission Checks

For school, journal, or committee submission, check:

- title page requirements;
- abstract and keywords;
- table of contents;
- list of figures and tables;
- margins, fonts, line spacing, page numbering;
- declarations, ethics statements, and acknowledgements;
- appendices required for data, instruments, code, or processing quality;
- anonymized copy if blind review is required;
- document metadata and tracked changes/comments.

## Version Hygiene

Keep the output root readable:

- one current deliverable per major version;
- archive intermediate builds under a dated folder;
- do not delete old versions unless explicitly requested;
- record which source files and commands produced the final deliverable when possible.
