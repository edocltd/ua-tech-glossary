#!/usr/bin/env python3
"""Parse raw glossary sources into structured YAML for ua-tech-glossary.

Usage:
    1. Extract PDF text: pdftotext source.pdf sources/raw/source.txt
    2. Run: python scripts/parse_sources.py
    
Requires raw text files in sources/raw/
"""

import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
RAW_DIR = BASE / "sources" / "raw"
OUTPUT = BASE / "sources" / "parsed_terms.txt"


def clean_watermark(text: str) -> str:
    """Remove TK SNTT watermarks from Microsoft glossary PDF."""
    lines = []
    for line in text.splitlines():
        if "ТК СНТТ" in line or "http://tc.terminology" in line:
            continue
        lines.append(line)
    return "\n".join(lines)


def parse_ms_glossary(raw_path: Path) -> list[dict]:
    """Parse Microsoft glossary PDF text dump (SS10)."""
    text = raw_path.read_text(encoding="utf-8", errors="replace")
    text = clean_watermark(text)
    terms = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line or line.isdigit() or len(line) < 2:
            i += 1
            continue
        if line and all(ord(c) < 128 or c in "®™" for c in line.replace(" ", "")):
            en_term = line.strip()
            if i + 1 < len(lines):
                next_line = lines[i + 1].strip()
                if next_line and any("\u0400" <= c <= "\u04FF" for c in next_line):
                    uk_term = next_line.strip()
                    if len(en_term) < 100 and len(uk_term) < 200:
                        terms.append({"en": en_term, "uk": uk_term, "source": "microsoft-glossary-ss10"})
        i += 1
    return terms


def parse_cyber_glossary(raw_path: Path, source_id: str = "cyber-glossary") -> list[dict]:
    """Parse cybersecurity glossary PDF text dump."""
    text = raw_path.read_text(encoding="utf-8", errors="replace")
    terms = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if " — " in line or " – " in line:
            parts = re.split(r"\s*[—–]\s*", line, maxsplit=1)
            if len(parts) == 2:
                en_part = parts[0].strip()
                uk_part = parts[1].strip()
                if (any(c.isalpha() and ord(c) < 128 for c in en_part) and
                    any("\u0400" <= c <= "\u04FF" for c in uk_part)):
                    if len(en_part) < 100 and len(uk_part) < 200:
                        terms.append({"en": en_part, "uk": uk_part, "source": source_id})
    return terms


def deduplicate(terms: list[dict]) -> list[dict]:
    """Remove duplicate en terms, keeping first occurrence."""
    seen = set()
    result = []
    for t in terms:
        key = t["en"].lower().strip()
        if key not in seen and len(key) > 1:
            seen.add(key)
            result.append(t)
    return result


if __name__ == "__main__":
    all_terms = []

    ms_path = RAW_DIR / "ms_glossary_raw.txt"
    if ms_path.exists():
        print("=== Parsing Microsoft Glossary ===")
        ms = parse_ms_glossary(ms_path)
        print(f"  Found: {len(ms)}, after dedup: {len(deduplicate(ms))}")
        all_terms.extend(ms)

    for cyber_file in sorted(RAW_DIR.glob("cyber*_raw.txt")):
        print(f"=== Parsing {cyber_file.name} ===")
        cy = parse_cyber_glossary(cyber_file, source_id=cyber_file.stem)
        print(f"  Found: {len(cy)}, after dedup: {len(deduplicate(cy))}")
        all_terms.extend(cy)

    all_dedup = deduplicate(all_terms)
    print(f"\n=== TOTAL: {len(all_dedup)} unique terms ===")

    with OUTPUT.open("w", encoding="utf-8") as f:
        for t in sorted(all_dedup, key=lambda x: x["en"].lower()):
            f.write(f'{t["en"]} → {t["uk"]} [{t["source"]}]\n')

    print(f"Saved to {OUTPUT}")
