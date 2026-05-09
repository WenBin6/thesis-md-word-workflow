# Agent Instructions

This repository contains a portable thesis workflow skill for AI-assisted academic writing.

All agents should:

1. Read `SKILL.md` before performing thesis writing, conversion, or audit tasks.
2. Treat source drafts as the canonical files and generated deliverables as outputs.
3. Use `references/` only when task details require more guidance.
4. Use `scripts/` for portable conversion and audit tasks when no stronger project tooling exists.
5. Avoid fabricating citations, evidence, datasets, interviews, quotations, statistics, or research results.
6. Match claim strength to research design and evidence quality.
7. Preserve privacy, confidentiality, and blind-review anonymity.
8. Run or recommend source and deliverable audits before completion.
9. Report final output paths, changed files, commands run, PASS/FAIL status, and remaining manual checks.

Bundled scripts:

```text
scripts/md_to_docx.py      Markdown to DOCX conversion
scripts/audit_sources.py   source-draft risk scan
scripts/audit_docx.py      DOCX deliverable audit
```

For platform-specific entry points:

- Codex/OpenAI: `SKILL.md` and `agents/openai.yaml`
- Claude Code: `CLAUDE.md`
- Cursor: `.cursorrules`
- Generic agents: `AGENTS.md`
