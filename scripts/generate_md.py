#!/usr/bin/env python3
"""
Generate readable Markdown tables from glossary YAML files.

Usage:
  python scripts/generate_md.py

Creates glossary/md/{category}.md for each YAML file.
"""
import yaml
import os
import glob
import sys

GLOSSARY_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "glossary")
MD_DIR = os.path.join(GLOSSARY_DIR, "md")


def generate_md(yaml_path, md_path):
    with open(yaml_path, encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if not data:
        return 0

    cat = os.path.basename(yaml_path).replace(".yaml", "")
    approved = sum(1 for e in data if e.get("status") == "approved")

    lines = [
        f"# {cat}",
        "",
        f"**{len(data)} terms** | **{approved} approved**",
        "",
        "| EN | UK | Alternatives | Status |",
        "|---|---|---|---|",
    ]

    for e in sorted(data, key=lambda x: x["en"]):
        en = e["en"]
        uk = e["uk"]
        alts = ", ".join(e.get("uk_alt", [])[:3])
        status = "✅" if e.get("status") == "approved" else "🔍"
        lines.append(f"| {en} | {uk} | {alts} | {status} |")

    lines.extend(["", "---", "✅ = approved · 🔍 = review", ""])

    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    return len(data)


def main():
    os.makedirs(MD_DIR, exist_ok=True)

    total = 0
    for yaml_path in sorted(glob.glob(os.path.join(GLOSSARY_DIR, "*.yaml"))):
        if "_schema" in yaml_path:
            continue
        cat = os.path.basename(yaml_path).replace(".yaml", "")
        md_path = os.path.join(MD_DIR, f"{cat}.md")
        count = generate_md(yaml_path, md_path)
        total += count
        print(f"  {cat}.md: {count} entries")

    print(f"\nTotal: {total} entries in {MD_DIR}")


if __name__ == "__main__":
    main()
