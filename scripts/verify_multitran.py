#!/usr/bin/env python3
"""
Multitran term VERIFIER (not scraper).
Looks up each term from our glossary on Multitran and compares translations.

Usage:
  python scripts/verify_multitran.py glossary/general.yaml
  python scripts/verify_multitran.py glossary/*.yaml

Output: raw/multitran_verified.json — list of corrections/confirmations
Ctrl+C saves progress immediately.
"""
import requests, time, json, re, sys, signal, glob, yaml
from pathlib import Path
from bs4 import BeautifulSoup

DELAY = 3  # seconds between requests
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
OUTPUT = Path("raw/multitran_verified.json")

results = []
running = True
checked = set()


def save():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    confirmed = sum(1 for r in results if r["status"] == "confirmed")
    corrected = sum(1 for r in results if r["status"] == "corrected")
    not_found = sum(1 for r in results if r["status"] == "not_found")
    print(f"\n  Saved {len(results)}: {confirmed} confirmed, {corrected} corrected, {not_found} not found")


def on_exit(sig=None, frame=None):
    global running
    running = False
    print(f"\n=== Ctrl+C -> saving {len(results)} results ===")
    save()
    sys.exit(0)

signal.signal(signal.SIGINT, on_exit)
signal.signal(signal.SIGTERM, on_exit)


def lookup_term(en_term):
    """Search Multitran for a specific EN term, return list of UK translations."""
    url = "https://www.multitran.com/m.exe"
    params = {"s": en_term, "l1": "1", "l2": "33"}
    try:
        r = requests.get(url, params=params, headers=HEADERS, timeout=15)
        r.raise_for_status()
    except Exception as e:
        return None, str(e)

    soup = BeautifulSoup(r.text, "html.parser")
    translations = []

    # Multitran search results: tables with class "multitable"
    # Each row: EN term | UK translation | subject | author
    for td in soup.find_all("td", class_="trans"):
        # "trans" class cells contain translations
        links = td.find_all("a")
        for link in links:
            uk = link.get_text(strip=True)
            if uk and re.search(r'[а-яіїєґ]', uk):
                translations.append(uk.lower().strip())

    # Alternative: find all links in result that point to uk translations
    if not translations:
        for a in soup.find_all("a"):
            href = a.get("href", "")
            if "l1=33&l2=1" in href or "l1=33" in href:
                uk = a.get_text(strip=True)
                if uk and re.search(r'[а-яіїєґ]', uk) and len(uk) > 1:
                    translations.append(uk.lower().strip())

    return list(dict.fromkeys(translations)), None  # dedupe preserving order


def main():
    global results, checked

    # Load existing progress
    if OUTPUT.exists():
        results = json.load(open(OUTPUT, encoding="utf-8"))
        checked = {r["en"] for r in results}
        print(f"Resume: {len(checked)} already checked")

    # Load glossary terms
    terms = []
    patterns = sys.argv[1:] if len(sys.argv) > 1 else ["glossary/*.yaml"]
    for pattern in patterns:
        for f in glob.glob(pattern):
            if "_schema" in f:
                continue
            data = yaml.safe_load(open(f, encoding="utf-8"))
            if data:
                for e in data:
                    if isinstance(e, dict) and "en" in e and e["en"] not in checked:
                        terms.append(e)

    print(f"Terms to verify: {len(terms)}")
    print(f"Delay: {DELAY}s | Ctrl+C to stop and save\n")

    for i, entry in enumerate(terms):
        if not running:
            break

        en = entry["en"]
        our_uk = entry["uk"]

        multitran_uks, error = lookup_term(en)
        time.sleep(DELAY)

        if error:
            print(f"  [{i+1}/{len(terms)}] {en} -> ERROR: {error}")
            continue

        if not multitran_uks:
            results.append({
                "en": en,
                "our_uk": our_uk,
                "multitran_uk": [],
                "status": "not_found"
            })
            print(f"  [{i+1}/{len(terms)}] {en} -> not found on Multitran")
        elif our_uk in multitran_uks:
            results.append({
                "en": en,
                "our_uk": our_uk,
                "multitran_uk": multitran_uks[:3],
                "status": "confirmed"
            })
            print(f"  [{i+1}/{len(terms)}] {en} -> CONFIRMED: {our_uk}")
        else:
            results.append({
                "en": en,
                "our_uk": our_uk,
                "multitran_uk": multitran_uks[:5],
                "status": "corrected",
                "suggested": multitran_uks[0]
            })
            print(f"  [{i+1}/{len(terms)}] {en} -> MISMATCH: ours={our_uk} | mt={multitran_uks[0]}")

        if (i + 1) % 20 == 0:
            save()

    save()
    print(f"\nDone: {len(results)} terms verified")


if __name__ == "__main__":
    main()
