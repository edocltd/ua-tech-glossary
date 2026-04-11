# How to contribute to ua-tech-glossary

🌐 **Language / Мова:** [English](CONTRIBUTING.md) | [Українська](CONTRIBUTING.uk.md)

Thanks for your interest! This glossary lives thanks to the community.

## 🐛 Found a translation error

1. Make sure an [Issue doesn't already exist](../../issues?q=is:open+label:fix-translation)
2. Create an Issue with the `fix-translation` label:
   - EN term
   - Current UK translation (what's there now)
   - Correct UK translation (what it should be)
   - Reasoning (optional)
3. Or submit a PR directly — edit the relevant YAML file

## ➕ Add a new term

### Via Issue (easier)

Create an Issue with the `new-term` label:
- EN term (lowercase, except abbreviations)
- UK translation (living, as developers actually say it)
- Category (general / dev / security / networking / hardware / databases / ui-ux / cloud / ai-ml / devops-ci)

### Via Pull Request

1. Fork the repository
2. Add an entry to the correct `glossary/{category}.yaml` file
3. Follow the format:

```yaml
- en: new term
  uk: living translation
  uk_alt:
    - formal variant
  status: review
  category: dev
```

### Entry rules

| Field | Rule |
|---|---|
| `en` | lowercase, except abbreviations (API, HTTP, DNS) |
| `uk` | Living translation first: баг, деплой, коміт |
| `uk_alt` | 1-3 formal/standard alternatives, if they differ |
| `status` | `review` for new entries. Only maintainer sets `approved` |
| `category` | Must match the YAML filename |
| `pos` | Optional: noun, verb, adj, abbr, phrase |

### What NOT to add

- Common words without IT context (day, blue, book)
- Specific product names (iPhone 16, Windows 11)
- Full sentences instead of terms
- Duplicates of existing entries

## 🗳 Voting on translations

Disputed translations are discussed in Issues with the `term-review` label.

**Process:**
1. Issue author describes the problem and proposes variants
2. Community votes with 👍/👎 reactions on variants
3. After 7 days, the variant with most support becomes `uk`
4. Other variants move to `uk_alt`

## 💻 Code and scripts

Scripts in `scripts/` are tools for working with the glossary:

- `verify_multitran.py` — verify terms via Multitran
- `scrape_multitran.py` — Multitran parser (run locally, not in CI)

PRs with scripts are welcome: validators, converters, integrations.

## 📝 Commits

Format: `type: short description`

```
feat: add 50 cloud computing terms
fix: correct translation of "deploy" to "деплой"
docs: update sources registry
chore: sort entries alphabetically
```

Types: `feat`, `fix`, `docs`, `chore`, `refactor`.

## ⚖️ Translation principles

1. **Living first** — how IT professionals actually speak (баг, not помилка; деплой, not розгортання)
2. **Formal as alternative** — standard translation in `uk_alt`
3. **Context decides** — if a term translates differently in different contexts, use the `context` field
4. **No purism** — transliteration is OK if commonly used (роутер, плагін, фреймворк)
5. **One term = one entry** — don't duplicate across files
