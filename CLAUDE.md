# CLAUDE.md — Rules for AI agents working on this project

## Project purpose

ua-tech-glossary is a bilingual (English ↔ Ukrainian) standardized IT terminology glossary. The goal is consistency: every project using this glossary translates the same term the same way.

## File structure rules

- `glossary/*.yaml` — term entries, one file per category
- `sources/` — raw data from external sources (TBX, PO, CSV)
- `scripts/` — Python 3.10+ processing tools
- `dist/` — generated output files (JSON, CSV, TBX). NEVER edit manually
- `proposals/` — community-submitted sources and terms
- `docs/` — methodology, decisions, guides

## YAML glossary format

Every term entry MUST follow `glossary/_schema.yaml`. Required fields:
- `term_en` — English term (lowercase unless proper noun)
- `term_uk` — array of Ukrainian translations with `value`, `context`, `preferred`
- `category` — must match filename (e.g. `git-vcs` for `git-vcs.yaml`)
- `status` — one of: `draft`, `review`, `approved`, `deprecated`
- `added` — ISO date

## Translation rules

1. Git/CLI commands are NEVER translated: `git commit`, `checkout`, `rebase`
2. When a term is commonly used as transliteration (коміт, деплой, хук), prefer transliteration over calque
3. Always provide context for each translation variant
4. If sources disagree — document ALL variants with sources
5. `preferred: true` means "use this in new translations"
6. One term can have multiple `preferred: true` variants IF they are for different contexts

## Code standards

- Python 3.10+ (`list[str]` not `List[str]`, `str | None` not `Optional[str]`)
- No external dependencies for core scripts (stdlib only)
- `Path` objects, not string concatenation for paths
- Every script has `--help` with argparse
- UTF-8 everywhere, LF line endings

## Bilingual content

- README.md — English (primary)
- README.uk.md — Ukrainian
- CONTRIBUTING.md — English
- CONTRIBUTING.uk.md — Ukrainian
- Glossary entries contain BOTH languages by design
- Git commit messages — English, conventional commits format

## Commit messages

```
type(scope): description

feat(glossary): add 15 web-frontend terms
fix(schema): correct required fields validation
docs(readme): update sources registry
chore(ci): add YAML validation workflow
```

## What NOT to do

- Never edit files in `dist/` — they are generated
- Never merge sources without documenting provenance
- Never mark a term `approved` without at least one source
- Never add terms without `term_en` AND at least one `term_uk` variant
- Never remove a term — mark as `deprecated` with reason
