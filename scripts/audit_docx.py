#!/usr/bin/env python3
"""Audit a DOCX thesis deliverable for common structural and review risks."""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path


DEFAULT_PATTERNS = {
    "placeholder": r"\b(TODO|TBD|FIXME|placeholder|insert citation|needs source)\b|待补|占位符",
    "identity": r"author name|advisor|supervisor|acknowledgements?|biography|signature|affiliation|workplace|institution name|company name|participant name|申请人|指导老师|致谢|个人简历",
    "causal_overclaim": r"\b(proves?|causes?|fully explains?|decisively demonstrates?|universally applies)\b|完全证明|决定性|严格因果|强因果",
    "ai_residue": r"as an AI|draft note|rewrite this|润色这段|请补充",
}

ALLOWED_CONTEXT = {
    "causal_overclaim": re.compile(
        r"does not prove|do not prove|not prove|not causal|not a randomized|"
        r"cannot infer|cannot be interpreted as causal|"
        r"不能证明|不证明|不是严格因果|不能推断|不作因果",
        re.IGNORECASE,
    )
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Audit DOCX structure, metadata, and risk patterns.")
    parser.add_argument("docx", help="DOCX file to audit.")
    parser.add_argument("--pattern", action="append", default=[], help="Extra regex pattern to scan.")
    parser.add_argument("--json", action="store_true", help="Emit JSON report.")
    parser.add_argument("--fail-on-hit", action="store_true", help="Exit nonzero on text/metadata risk hits.")
    return parser.parse_args()


def get_metadata(path: Path) -> dict[str, str]:
    metadata: dict[str, str] = {}
    with zipfile.ZipFile(path) as zf:
        for name in ("docProps/core.xml", "docProps/app.xml", "docProps/custom.xml"):
            if name in zf.namelist():
                raw = zf.read(name).decode("utf-8", errors="replace")
                plain = re.sub(r"<[^>]+>", " ", raw)
                metadata[name] = re.sub(r"\s+", " ", plain).strip()
    return metadata


def scan_text(text: str, patterns: dict[str, str]) -> list[dict[str, object]]:
    hits: list[dict[str, object]] = []
    lines = text.splitlines()
    for label, pattern in patterns.items():
        regex = re.compile(pattern, re.IGNORECASE)
        for line_no, line in enumerate(lines, start=1):
            if regex.search(line):
                allowed = ALLOWED_CONTEXT.get(label)
                if allowed and allowed.search(line):
                    continue
                hits.append({"line": line_no, "label": label, "text": line.strip()[:240]})
    return hits


def main() -> int:
    args = parse_args()
    path = Path(args.docx)
    if not path.exists():
        raise SystemExit(f"DOCX not found: {path}")

    try:
        from docx import Document
    except ImportError as exc:
        raise SystemExit("python-docx is required. Install python-docx to audit DOCX files.") from exc

    patterns = dict(DEFAULT_PATTERNS)
    for idx, pattern in enumerate(args.pattern, start=1):
        patterns[f"extra_{idx}"] = pattern

    doc = Document(str(path))
    paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    text = "\n".join(paragraphs)
    headings = [
        {"text": p.text.strip(), "style": p.style.name if p.style else ""}
        for p in doc.paragraphs
        if p.text.strip() and p.style and "Heading" in p.style.name
    ]
    figure_captions = [p for p in paragraphs if re.match(r"^(Figure|Fig\.|图)\s*\d+", p, re.IGNORECASE)]
    table_captions = [p for p in paragraphs if re.match(r"^(Table|表)\s*\d+", p, re.IGNORECASE)]
    references_present = bool(re.search(r"(^|\n)(References|Bibliography|参考文献)(\n|$)", text, re.IGNORECASE))
    metadata = get_metadata(path)

    text_hits = scan_text(text, patterns)
    metadata_hits = []
    identity_regex = re.compile(DEFAULT_PATTERNS["identity"], re.IGNORECASE)
    for name, value in metadata.items():
        if identity_regex.search(value):
            metadata_hits.append({"part": name, "text": value[:240]})

    report = {
        "status": "FAIL" if text_hits or metadata_hits else "PASS",
        "file": str(path),
        "paragraphs": len(paragraphs),
        "headings": len(headings),
        "tables": len(doc.tables),
        "inline_shapes": len(doc.inline_shapes),
        "figure_captions": len(figure_captions),
        "table_captions": len(table_captions),
        "references_present": references_present,
        "text_hits": text_hits,
        "metadata_hits": metadata_hits,
        "metadata_parts": list(metadata.keys()),
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(
            "status={status} paragraphs={paragraphs} headings={headings} tables={tables} "
            "inline_shapes={inline_shapes} figure_captions={figure_captions} "
            "table_captions={table_captions} references_present={references_present}".format(**report)
        )
        for hit in text_hits:
            print(f"text:{hit['line']} [{hit['label']}] {hit['text']}")
        for hit in metadata_hits:
            print(f"metadata:{hit['part']} {hit['text']}")

    return 1 if (text_hits or metadata_hits) and args.fail_on_hit else 0


if __name__ == "__main__":
    sys.exit(main())
