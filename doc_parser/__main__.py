"""Command line entry point: python -m doc_parser resume.txt  (or: doc-parser resume.txt)"""

import argparse
import json
import sys

from .parser import DocumentParser


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog="doc-parser",
        description="Parse a plain-text resume/document and print sections, emails, phones, name candidates and skills as JSON.",
    )
    ap.add_argument("file", nargs="?", help="text file to parse (default: stdin)")
    ap.add_argument("--search", metavar="KEYWORD", help="also print context snippets around KEYWORD")
    ap.add_argument("--sections", metavar="A,B,C", help="comma-separated custom section headers instead of the resume defaults")
    args = ap.parse_args(argv)

    text = open(args.file, encoding="utf-8").read() if args.file else sys.stdin.read()
    doc = DocumentParser(text)
    custom = {s.strip().upper() for s in args.sections.split(",")} if args.sections else None

    out = {
        "emails": doc.extract_emails(),
        "phone_numbers": doc.extract_phone_numbers(),
        "name_candidates": doc.extract_name(),
        "skills": doc.extract_skills(),
        "sections": doc.return_sections(custom_sections=custom),
    }
    if args.search:
        out["search"] = doc.search(args.search)
    json.dump(out, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
