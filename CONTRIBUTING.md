# Contributing to ua-tech-glossary

🌐 **Language / Мова:** [English](CONTRIBUTING.md) | [Українська](CONTRIBUTING.uk.md)

Thank you for your interest. This guide covers how to add terms, submit sources, and participate in decisions.

## Types of contributions

- **New terms** — add IT terms with Ukrainian translations and sources
- **New sources** — submit links to glossaries, PO files, termbases
- **Corrections** — fix errors, improve translations, add missing context
- **Scripts** — parsers, validators, generators
- **Decisions** — participate in voting on disputed terms

## Adding a term

1. Find the correct category file in `glossary/` (e.g. `git-vcs.yaml`)
2. Add an entry following the schema in `glossary/_schema.yaml`
3. Every term MUST have:
   - `term_en` — English term
   - At least one `term_uk` entry with `value`, `context`, `preferred`
   - `category` matching the filename
   - `status: draft` for new terms
   - `added` date
   - At least one source (even if "community-usage")
4. Create a PR with clear description

## Submitting a source

See [proposals/README.md](proposals/README.md) for instructions.

## Disputed terms

When community members disagree on translation:

1. Create a GitHub Discussion with tag `term-vote`
2. Present all variants with sources and arguments
3. Community votes (minimum 3 votes to decide)
4. Decision documented in `docs/decisions/{term}.md`
5. Term updated to `status: approved`

## Code standards

- Python 3.10+, no external dependencies for core scripts
- `Path` objects for file paths
- Commit messages: conventional commits in English

## License

By contributing, you agree your work is licensed under MIT.
