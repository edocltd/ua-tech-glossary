#!/usr/bin/env python3
"""
Multitran IT category scraper (en→uk, sc=138).
Run locally from your PC, NOT from CI/CD.
Respects rate limits: 3 sec delay between requests.

Usage: python scripts/scrape_multitran.py --output raw/multitran_it.json
"""
import requests
import time
import json
import re
import sys
from pathlib import Path
from bs4 import BeautifulSoup

BASE = "https://www.multitran.com/m.exe"
PARAMS = {"a": "110", "l1": "1", "l2": "33", "sc": "138"}
DELAY = 3  # seconds between requests
LETTERS = list("abcdefghijklmnopqrstuvwxyz")
HEADERS = {"User-Agent": "Mozilla/5.0 (glossary-research)"}


def fetch_page(letter=None, start_term=None):
    """Fetch one page of entries."""
    params = dict(PARAMS)
    if letter:
        params["letter"] = letter
    if start_term:
        params["s"] = start_term
        params["pos"] = "0"
    
    try:
        r = requests.get(BASE, params=params, headers=HEADERS, timeout=15)
        r.raise_for_status()
        return r.text
    except Exception as e:
        print(f"  Error: {e}")
        return None


def parse_entries(html):
    """Extract (en, uk) pairs from Multitran page HTML."""
    soup = BeautifulSoup(html, "html.parser")
    entries = []
    
    # Find the main table with entries
    # Pattern: table rows with 3 cells: en_link | uk_link | author
    for tr in soup.find_all("tr"):
        tds = tr.find_all("td")
        if len(tds) < 2:
            continue
        
        # First cell: EN term (link)
        en_link = tds[0].find("a")
        uk_link = tds[1].find("a")
        
        if en_link and uk_link:
            en = en_link.get_text(strip=True)
            uk = uk_link.get_text(strip=True)
            if en and uk and len(en) > 1 and len(uk) > 1:
                entries.append({"en": en.lower(), "uk": uk})
    
    # Find "next page" link (>>)
    next_link = soup.find("a", string=">>")
    next_term = None
    if next_link and next_link.get("href"):
        m = re.search(r"s=([^&]+)", next_link["href"])
        if m:
            next_term = m.group(1).replace("+", " ")
    
    return entries, next_term


def scrape_letter(letter, max_pages=50):
    """Scrape all pages for a given letter."""
    all_entries = []
    print(f"\nLetter {letter.upper()}:")
    
    html = fetch_page(letter=letter)
    if not html:
        return all_entries
    
    entries, next_term = parse_entries(html)
    all_entries.extend(entries)
    print(f"  Page 1: {len(entries)} entries")
    
    page = 2
    while next_term and page <= max_pages:
        time.sleep(DELAY)
        html = fetch_page(start_term=next_term)
        if not html:
            break
        entries, next_term = parse_entries(html)
        if not entries:
            break
        all_entries.extend(entries)
        print(f"  Page {page}: {len(entries)} entries (total: {len(all_entries)})")
        page += 1
    
    return all_entries


def main():
    output = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("raw/multitran_it.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    
    all_entries = []
    for letter in LETTERS:
        entries = scrape_letter(letter)
        all_entries.extend(entries)
        print(f"  Subtotal: {len(all_entries)}")
        time.sleep(DELAY)  # extra pause between letters
    
    # Deduplicate
    seen = set()
    unique = []
    for e in all_entries:
        key = e["en"].lower()
        if key not in seen:
            seen.add(key)
            unique.append(e)
    
    print(f"\nTotal: {len(all_entries)} raw, {len(unique)} unique")
    
    with open(output, "w", encoding="utf-8") as f:
        json.dump(unique, f, ensure_ascii=False, indent=2)
    print(f"Saved to {output}")


if __name__ == "__main__":
    main()
