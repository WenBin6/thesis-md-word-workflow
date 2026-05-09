#!/usr/bin/env python3
"""Convert Markdown thesis drafts to DOCX.

Uses Pandoc when available. Falls back to a small python-docx converter so the
skill remains useful on machines without Pandoc.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Convert one or more Markdown files to DOCX.")
    parser.add_argument("inputs", nargs="+", help="Markdown files, in document order.")
    parser.add_argument("-o", "--output", required=True, help="Output .docx path.")
    parser.add_argument("--template", help="Optional reference/template .docx.")
    parser.add_argument("--bibliography", help="Optional bibliography file for Pandoc citeproc.")
    parser.add_argument("--standalone", action="store_true", help="Pass --standalone to Pandoc.")
    parser.add_argument("--no-pandoc", action="store_true", help="Force python-docx fallback.")
    return parser.parse_args()


def require_inputs(paths: list[Path]) -> None:
    missing = [str(path) for path in paths if not path.exists()]
    if missing:
        raise SystemExit(f"Missing input file(s): {', '.join(missing)}")


def run_pandoc(args: argparse.Namespace, inputs: list[Path], output: Path) -> bool:
    pandoc = shutil.which("pandoc")
    if args.no_pandoc or not pandoc:
        return False

    cmd = [pandoc, *map(str, inputs), "--from", "markdown", "--to", "docx", "--output", str(output)]
    if args.standalone:
        cmd.append("--standalone")
    if args.template:
        template = Path(args.template)
        if not template.exists():
            raise SystemExit(f"Template not found: {template}")
        cmd.extend(["--reference-doc", str(template)])
    if args.bibliography:
        bibliography = Path(args.bibliography)
        if not bibliography.exists():
            raise SystemExit(f"Bibliography not found: {bibliography}")
        cmd.extend(["--citeproc", "--bibliography", str(bibliography)])

    subprocess.run(cmd, check=True)
    return True


def strip_inline_markup(text: str) -> str:
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", text)
    return text


def is_table_separator(line: str) -> bool:
    cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell or "") for cell in cells)


def parse_table(lines: list[str], start: int) -> tuple[list[list[str]], int] | None:
    if start + 1 >= len(lines):
        return None
    if "|" not in lines[start] or not is_table_separator(lines[start + 1]):
        return None

    rows: list[list[str]] = []
    i = start
    while i < len(lines) and "|" in lines[i]:
        if i != start + 1:
            rows.append([strip_inline_markup(cell.strip()) for cell in lines[i].strip().strip("|").split("|")])
        i += 1
    return rows, i


def add_markdown_to_doc(doc, markdown: str, base_dir: Path) -> None:
    in_code = False
    code_buffer: list[str] = []
    lines = markdown.splitlines()
    i = 0

    while i < len(lines):
        line = lines[i].rstrip()

        if line.strip().startswith("```"):
            if in_code:
                para = doc.add_paragraph()
                run = para.add_run("\n".join(code_buffer))
                run.font.name = "Courier New"
                code_buffer = []
                in_code = False
            else:
                in_code = True
            i += 1
            continue

        if in_code:
            code_buffer.append(line)
            i += 1
            continue

        table = parse_table(lines, i)
        if table:
            rows, next_i = table
            if rows:
                width = max(len(row) for row in rows)
                tbl = doc.add_table(rows=len(rows), cols=width)
                tbl.style = "Table Grid"
                for r, row in enumerate(rows):
                    for c in range(width):
                        tbl.cell(r, c).text = row[c] if c < len(row) else ""
            i = next_i
            continue

        image_match = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", line.strip())
        if image_match:
            alt, image_path = image_match.groups()
            path = (base_dir / image_path).resolve()
            if path.exists():
                try:
                    doc.add_picture(str(path))
                except Exception as exc:  # noqa: BLE001 - report and continue in fallback mode.
                    doc.add_paragraph(f"[Image not inserted: {image_path}; {exc}]")
            else:
                doc.add_paragraph(f"[Missing image: {image_path}; {alt}]")
            i += 1
            continue

        heading = re.match(r"^(#{1,6})\s+(.+)$", line)
        if heading:
            level = min(len(heading.group(1)), 4)
            doc.add_heading(strip_inline_markup(heading.group(2)), level=level)
            i += 1
            continue

        numbered = re.match(r"^\s*\d+[.)]\s+(.+)$", line)
        if numbered:
            doc.add_paragraph(strip_inline_markup(numbered.group(1)), style="List Number")
            i += 1
            continue

        bullet = re.match(r"^\s*[-*+]\s+(.+)$", line)
        if bullet:
            doc.add_paragraph(strip_inline_markup(bullet.group(1)), style="List Bullet")
            i += 1
            continue

        if line.strip():
            doc.add_paragraph(strip_inline_markup(line.strip()))
        i += 1


def fallback_convert(inputs: list[Path], output: Path, template: str | None, bibliography: str | None) -> None:
    try:
        from docx import Document
    except ImportError as exc:
        raise SystemExit("python-docx is required for fallback conversion. Install pandoc or python-docx.") from exc

    doc = Document(template) if template and Path(template).exists() else Document()
    for idx, path in enumerate(inputs):
        if idx:
            doc.add_page_break()
        add_markdown_to_doc(doc, path.read_text(encoding="utf-8"), path.parent)

    if bibliography:
        bib_path = Path(bibliography)
        if bib_path.exists():
            doc.add_page_break()
            doc.add_heading("References", level=1)
            doc.add_paragraph(
                "Bibliography was appended as raw text by fallback converter. "
                "Use Pandoc with citeproc for formatted references."
            )
            doc.add_paragraph(bib_path.read_text(encoding="utf-8", errors="replace"))

    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)


def main() -> int:
    args = parse_args()
    inputs = [Path(item) for item in args.inputs]
    output = Path(args.output)
    require_inputs(inputs)
    output.parent.mkdir(parents=True, exist_ok=True)

    if run_pandoc(args, inputs, output):
        print(f"status=PASS converter=pandoc output={output}")
    else:
        fallback_convert(inputs, output, args.template, args.bibliography)
        print(f"status=PASS converter=python-docx-fallback output={output}")
        print("warning=Fallback converter preserves basic structure only; use Pandoc for full citation/style fidelity.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
