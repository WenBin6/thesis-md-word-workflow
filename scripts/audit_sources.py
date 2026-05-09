#!/usr/bin/env python3
"""Audit Markdown/source thesis drafts for common submission risks."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


DEFAULT_PATTERNS = {
    "placeholder": r"\b(TODO|TBD|FIXME|placeholder|insert citation|needs source)\b|待补|占位符",
    "ai_residue": r"as an AI|draft note|rewrite this|润色这段|请补充",
    "identity": r"author name|advisor|supervisor|acknowledgements?|biography|signature|affiliation|workplace|institution name|company name|participant name|申请人|指导老师|致谢|个人简历",
    "causal_overclaim": r"\b(proves?|causes?|fully explains?|decisively demonstrates?|universally applies)\b|完全证明|决定性|严格因果|强因果",
    "method_mismatch": r"randomized experiment|A/B test|A/B测试|实验组",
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
    parser = argparse.ArgumentParser(description="Audit source drafts for common thesis risks.")
    parser.add_argument("paths", nargs="+", help="Files or directories to scan.")
    parser.add_argument("--ext", default=".md,.markdown,.txt", help="Comma-separated extensions to scan.")
    parser.add_argument("--pattern", action="append", default=[], help="Extra regex pattern to scan.")
    parser.add_argument("--json", action="store_true", help="Emit JSON report.")
    parser.add_argument("--fail-on-hit", action="store_true", help="Exit nonzero if any hit is found.")
    return parser.parse_args()


def iter_files(paths: list[str], extensions: set[str]) -> list[Path]:
    files: list[Path] = []
    for item in paths:
        path = Path(item)
        if path.is_dir():
            files.extend(p for p in path.rglob("*") if p.is_file() and p.suffix.lower() in extensions)
        elif path.is_file() and (not extensions or path.suffix.lower() in extensions):
            files.append(path)
    return sorted(set(files))


def scan_file(path: Path, patterns: dict[str, str]) -> list[dict[str, object]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    hits: list[dict[str, object]] = []
    for label, pattern in patterns.items():
        regex = re.compile(pattern, re.IGNORECASE)
        for line_no, line in enumerate(lines, start=1):
            if regex.search(line):
                allowed = ALLOWED_CONTEXT.get(label)
                if allowed and allowed.search(line):
                    continue
                hits.append({"file": str(path), "line": line_no, "label": label, "text": line.strip()[:240]})
    return hits


def main() -> int:
    args = parse_args()
    extensions = {ext.strip().lower() for ext in args.ext.split(",") if ext.strip()}
    patterns = dict(DEFAULT_PATTERNS)
    for idx, pattern in enumerate(args.pattern, start=1):
        patterns[f"extra_{idx}"] = pattern

    files = iter_files(args.paths, extensions)
    hits: list[dict[str, object]] = []
    for path in files:
        hits.extend(scan_file(path, patterns))

    report = {"status": "FAIL" if hits else "PASS", "files_scanned": len(files), "hits": hits}
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"status={report['status']} files_scanned={len(files)} hits={len(hits)}")
        for hit in hits:
            print(f"{hit['file']}:{hit['line']} [{hit['label']}] {hit['text']}")

    return 1 if hits and args.fail_on_hit else 0


if __name__ == "__main__":
    sys.exit(main())
