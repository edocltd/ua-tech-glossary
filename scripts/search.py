#!/usr/bin/env python3
"""
Search terms in the glossary.

Usage:
  python scripts/search.py firewall
  python scripts/search.py "pull request"
  python scripts/search.py деплой
  python scripts/search.py --category dev deploy
"""
import yaml
import glob
import os
import sys
import re

GLOSSARY_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "glossary")


def load_all():
    entries = []
    for f in sorted(glob.glob(os.path.join(GLOSSARY_DIR, "*.yaml"))):
        if "_schema" in f:
            continue
        cat = os.path.basename(f).replace(".yaml", "")
        data = yaml.safe_load(open(f, encoding="utf-8"))
        if data:
            for e in data:
                if isinstance(e, dict) and "en" in e:
                    e.setdefault("category", cat)
                    entries.append(e)
    return entries


def search(query, category=None):
    entries = load_all()
    q = query.lower()
    results = []

    for e in entries:
        if category and e.get("category") != category:
            continue

        en = e["en"].lower()
        uk = e["uk"].lower()
        alts = " ".join(e.get("uk_alt", [])).lower()

        # Match in EN, UK, or alternatives
        if q in en or q in uk or q in alts:
            results.append(e)

    return results


def print_results(results, query):
    if not results:
        print(f"  Nothing found for '{query}'")
        return

    print(f"  Found {len(results)} result(s) for '{query}':\n")
    for e in results:
        st = "✅" if e.get("status") == "approved" else "🔍"
        alts = ", ".join(e.get("uk_alt", [])[:3])
        alt_str = f"  alt: {alts}" if alts else ""
        ctx = f"  [{e.get('context')}]" if e.get("context") else ""
        print(f"  {st} [{e['category']:12s}] {e['en']:35s} → {e['uk']}{alt_str}{ctx}")


def main():
    args = sys.argv[1:]
    category = None

    if "--category" in args:
        idx = args.index("--category")
        category = args[idx + 1]
        args = args[:idx] + args[idx + 2:]

    if not args:
        print("Usage: python scripts/search.py [--category dev] <query>")
        print("\nExamples:")
        print("  python scripts/search.py firewall")
        print('  python scripts/search.py "pull request"')
        print("  python scripts/search.py деплой")
        print("  python scripts/search.py --category security encrypt")
        return

    query = " ".join(args)
    results = search(query, category)
    print_results(results, query)


if __name__ == "__main__":
    main()
