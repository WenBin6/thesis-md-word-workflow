# Deliverable Generation Commands

This reference gives generic command patterns. Replace placeholders with the project’s actual tools and paths.

## Project Variables

Define these first:

- `<source-root>`: Markdown or source draft directory.
- `<output-root>`: generated deliverables directory.
- `<template-docx>`: required Word template, if any.
- `<current-good-docx>`: latest valid deliverable with preserved media.
- `<final-docx>`: new output file.

## Common Pandoc Pattern

```powershell
pandoc "<source-root>/<chapter>.md" `
  --from markdown `
  --to docx `
  --reference-doc "<template-docx>" `
  --output "<output-root>/<chapter>.docx"
```

For a full thesis:

```powershell
pandoc "<source-root>/*.md" `
  --from markdown `
  --to docx `
  --reference-doc "<template-docx>" `
  --citeproc `
  --bibliography "<reference-root>/references.bib" `
  --output "<output-root>/<final-docx>"
```

## Bundled Portable Conversion

Use this when the project has no conversion scripts. The script uses Pandoc when available and otherwise falls back to a basic python-docx converter.

```powershell
python "<skill-root>/scripts/md_to_docx.py" `
  "<source-root>/chapter-01.md" "<source-root>/chapter-02.md" `
  --output "<output-root>/<final-docx>" `
  --template "<template-docx>" `
  --bibliography "<reference-root>/references.bib"
```

For maximum citation and style fidelity, install Pandoc and pass a reference DOCX. Without Pandoc, the fallback converter preserves basic headings, paragraphs, lists, simple Markdown tables, code blocks, and local images, but does not fully format citations.

## Project-Specific SOP Pattern

If a project has scripts for section refresh and merge, prefer them over hand assembly:

```powershell
python <tools>/refresh_sections.py --sections <changed-source-files>
python <tools>/merge_document.py --source "<current-good-docx>" --output "<final-docx>"
python <tools>/audit_document.py "<final-docx>"
```

If the merge output drops images, migrate or relink only missing figures:

```powershell
python <tools>/migrate_figures.py `
  --source "<current-good-docx>" `
  --target "<text-updated-docx>" `
  --output "<final-docx>" `
  --figures "<missing-figure-ids>"
```

## Latest-Version Check

```powershell
Get-ChildItem -LiteralPath "<output-root>" -Filter "*.docx" |
  Where-Object { $_.Name -notlike "~$*" } |
  Sort-Object LastWriteTime -Descending |
  Select-Object Name,Length,LastWriteTime
```

## Source-Newer-Than-Deliverable Check

```powershell
$doc = Get-Item -LiteralPath "<output-root>/<final-docx>"
Get-ChildItem -Path "<source-root>" -Recurse -File |
  Where-Object { $_.LastWriteTime -gt $doc.LastWriteTime } |
  Select-Object FullName,LastWriteTime
```

## Bundled Audits

```powershell
python "<skill-root>/scripts/audit_sources.py" "<source-root>" --fail-on-hit
python "<skill-root>/scripts/audit_docx.py" "<output-root>/<final-docx>"
```

Add extra project-specific scans with repeated `--pattern` arguments.
