# ua-tech-glossary

🌐 **Language / Мова:** [English](README.md) | [Українська](README.uk.md)

🇺🇦 Open standardized IT glossary English ↔ Ukrainian.

**Мета:** єдине джерело узгоджених перекладів IT-термінів для open-source проєктів, документації та локалізації ПЗ.

---

## Проблема

Кожен проєкт перекладає по-своєму:
- "repository" → репозиторій / сховище / репо
- "hook" → хук / гачок / перехоплювач
- "deploy" → деплой / розгортання / розкатка
- "pull request" → пул-реквест / запит на злиття / PR

Немає єдиного місця де подивитись **узгоджений** переклад з обґрунтуванням вибору.

## Як це працює

```
ДЖЕРЕЛА → ЗБІР → АНАЛІЗ → РЕЦЕНЗІЯ → ПУБЛІКАЦІЯ
   ↓        ↓       ↓         ↓          ↓
 Microsoft  парсинг  порівн.   community  YAML/JSON
 KDE/GNOME  ручний   контекст  голосув.   веб-сайт
 Mozilla    import   варіанти  PR review  API
 ДСТУ                обґрунт.
```

### Принципи

1. **Двосторонній** — en→uk І uk→en (шукаю "commit" → "коміт"; шукаю "коміт" → "commit")
2. **Контекстно-залежний** — один термін може мати різні переклади залежно від контексту/ПЗ
3. **Обґрунтований** — кожен вибір має пояснення ЧОМУ саме так
4. **Відстежуваний** — кожен термін вказує джерела звідки взято варіанти
5. **Машиночитабельний** — YAML/JSON для інтеграції в інші інструменти

---

## Структура проєкту

```
ua-tech-glossary/
├── README.md                    ← цей файл
├── CONTRIBUTING.md              ← як додавати терміни
├── METHODOLOGY.md               ← процедура аналізу
├── LICENSE                      ← MIT
│
├── glossary/                    ← основний глосарій (YAML)
│   ├── _schema.yaml             ← схема запису терміну
│   ├── general.yaml             ← загальні IT-терміни (A-Z)
│   ├── git-vcs.yaml             ← Git та контроль версій
│   ├── web-frontend.yaml        ← веб та фронтенд
│   ├── web-backend.yaml         ← бекенд та сервери
│   ├── devops-ci.yaml           ← DevOps, CI/CD, інфраструктура
│   ├── databases.yaml           ← бази даних
│   ├── security.yaml            ← безпека та криптографія
│   ├── ai-ml.yaml               ← AI, ML, data science
│   ├── mobile.yaml              ← мобільна розробка
│   └── ui-ux.yaml               ← інтерфейс та UX
│
├── sources/                     ← сирі дані з джерел
│   ├── microsoft-tbx/           ← дамп Microsoft Terminology (.tbx)
│   ├── kde-po/                  ← PO-файли KDE uk перекладу
│   ├── gnome-po/                ← PO-файли GNOME uk перекладу
│   ├── mozilla-po/              ← PO-файли Mozilla/Firefox uk
│   ├── wikipedia/               ← терміни з uk.wikipedia.org
│   ├── dstu/                    ← ДСТУ (якщо доступні)
│   └── community/               ← ручні подачі від спільноти
│
├── scripts/                     ← інструменти обробки
│   ├── parse_tbx.py             ← парсер Microsoft TBX → YAML
│   ├── parse_po.py              ← парсер PO-файлів → YAML
│   ├── merge_sources.py         ← злиття всіх джерел в один індекс
│   ├── build_json.py            ← генерація JSON для API/npm
│   ├── build_reverse.py         ← генерація uk→en зворотного індексу
│   ├── stats.py                 ← статистика покриття
│   └── validate_glossary.py     ← валідація YAML-схеми
│
├── dist/                        ← згенеровані файли для споживачів
│   ├── glossary.json            ← повний глосарій (JSON)
│   ├── glossary-reverse.json    ← uk→en зворотний
│   ├── glossary-flat.csv        ← плоский CSV для Excel/Sheets
│   └── glossary.tbx             ← TBX для CAT-інструментів
│
├── proposals/                   ← "стіл збору пропозицій"
│   └── README.md                ← інструкція як подавати
│
└── docs/
    ├── sources-registry.md      ← реєстр всіх джерел з URL
    ├── analysis-template.md     ← шаблон аналізу нового терміну
    ├── decisions/               ← рішення по спірних термінах
    │   ├── hook.md              ← приклад: чому "хук" а не "гачок"
    │   └── deploy.md
    └── integration-guide.md     ← як підключити до свого проєкту
```

---

## Формат запису терміну

```yaml
# glossary/_schema.yaml — приклад одного запису
- term_en: "pull request"
  term_uk:
    - value: "pull request"
      context: "GitHub, загальний контекст"
      preferred: true
      note: "Зберігаємо як GitHub-термін, не перекладаємо"
    - value: "запит на злиття"
      context: "GitLab, формальна документація"
      preferred: false
      note: "GitLab офіційно використовує 'merge request'"
  abbreviation: "PR"
  category: "git-vcs"
  pos: "noun"  # part of speech
  sources:
    - id: "microsoft-tbx"
      value: "запит на витяг"
      note: "Дослівний переклад, не прижився в спільноті"
    - id: "kde-po"
      value: "запит на злиття"
    - id: "community-usage"
      value: "pull request"
      note: "Найпоширеніший варіант на DOU.ua та у повсякденному вжитку"
  decision: "docs/decisions/pull-request.md"
  related: ["merge request", "commit", "branch"]
  added: "2026-04-10"
  updated: "2026-04-10"
  status: "approved"  # draft | review | approved | deprecated
```

---

## Джерела даних

### Автоматичні (парсинг)

| Джерело | Формат | URL | Покриття |
|---------|--------|-----|----------|
| Microsoft Terminology | TBX | [learn.microsoft.com](https://learn.microsoft.com/en-us/globalization/reference/microsoft-language-resources) | ~15K термінів, uk є |
| Microsoft Terminology (alt) | Search | [termic.me](https://termic.me) | Альтернативний пошук + VSCode strings |
| KDE l10n uk | PO | [l10n.kde.org](https://l10n.kde.org/) | Кілька тисяч UI-рядків |
| GNOME l10n uk | PO | [l10n.gnome.org](https://l10n.gnome.org/languages/uk/) | UI + документація |
| Mozilla/Firefox uk | PO | [pontoon.mozilla.org](https://pontoon.mozilla.org/uk/) | Веб-терміни |
| LibreOffice uk | PO | [translations.documentfoundation.org](https://translations.documentfoundation.org/) | Офісна термінологія |
| Wikipedia uk | MediaWiki API | [uk.wikipedia.org](https://uk.wikipedia.org/) | Технічні статті |

### Ручні / довідкові

| Джерело | Тип | Примітка |
|---------|-----|---------|
| ДСТУ 2481:2006 | Стандарт | Інформаційні технології. Терміни та визначення |
| ДСТУ ISO/IEC 2382 | Стандарт | Інформаційні технології. Словник |
| SUM (Словник укр. мови) | Словник | [sum.in.ua](https://sum.in.ua/) |
| Горох (IT-словник) | Спільнота | [goroh.pp.ua](https://goroh.pp.ua/) |
| DOU.ua | Спільнота | Фактичне вживання в UA IT-спільноті |
| Наші TRANSLATION_NOTES | Досвід | З проєктів claude-howto, repo-translator |

### Стіл збору пропозицій (proposals/)

Будь-хто може подати джерело через:
1. **GitHub Issue** з тегом `source-proposal`
2. **PR** до `proposals/` з описом джерела та посиланням
3. Формат подачі:
   ```yaml
   source_name: "Назва джерела"
   url: "https://..."
   format: "TBX | PO | CSV | HTML | manual"
   language_pair: "en-uk"
   estimated_terms: 500
   license: "MIT | CC-BY | public domain | unknown"
   submitted_by: "@github-handle"
   notes: "Короткий опис чому це корисне джерело"
   ```

---

## Процедура аналізу (METHODOLOGY.md)

### Етап 1: Збір варіантів

Для кожного терміну збираємо ВСІ знайдені переклади з усіх джерел:

```
"deploy" →
  Microsoft TBX:     "розгорнути" (дієслово), "розгортання" (іменник)
  KDE PO:            "розгортання"
  GNOME PO:          "впровадження"
  Mozilla:           "розгортання"
  DOU.ua usage:      "деплой" (розмовний), "розгортання" (формальний)
  Wikipedia:         "розгортання програмного забезпечення"
```

### Етап 2: Порівняльний аналіз

Для кожного варіанту оцінюємо за критеріями:

| Критерій | Вага | Опис |
|----------|------|------|
| Частота вживання | 30% | Наскільки поширений в UA IT-спільноті |
| Точність | 25% | Наскільки точно передає значення |
| Узгодженість | 20% | Чи збігається з іншими джерелами |
| Природність | 15% | Чи звучить природно українською |
| Стислість | 10% | Довжина відносно оригіналу |

### Етап 3: Контекстне розгалуження

Якщо термін має різні переклади залежно від контексту — фіксуємо ВСІ варіанти з позначкою контексту:

```yaml
- term_en: "release"
  term_uk:
    - value: "реліз"
      context: "Випуск ПЗ (GitHub release, software release)"
      preferred: true
    - value: "випуск"
      context: "Формальна документація, ДСТУ"
      preferred: false
    - value: "звільнення"
      context: "Memory release, resource release"
      preferred: true
      note: "В контексті управління ресурсами/пам'яттю"
```

### Етап 4: Рецензія

1. Автор створює PR з новим/оновленим записом
2. Мінімум 1 рецензент затверджує
3. Спірні терміни виносяться на голосування (GitHub Discussion)
4. Рішення фіксується в `docs/decisions/{term}.md`

### Етап 5: Публікація

Після мерджу PR автоматично:
1. Валідація YAML-схеми (CI)
2. Генерація `dist/` файлів (JSON, CSV, TBX)
3. Оновлення статистики покриття
4. Публікація нової версії (npm/PyPI якщо достатньо зрілий)

---

## Інтеграція

### Для repo-translator

```yaml
# .repo-translator.yaml
glossary: ua-tech-glossary/dist/glossary.json
```

### Для інших інструментів (JSON API)

```json
{
  "term_en": "commit",
  "term_uk": [
    {"value": "коміт", "context": "загальний", "preferred": true},
    {"value": "фіксація", "context": "формальний", "preferred": false}
  ],
  "category": "git-vcs",
  "abbreviation": null
}
```

### Як npm-пакет (майбутнє)

```javascript
import { lookup } from 'ua-tech-glossary';
lookup('commit');        // → { preferred: "коміт", alternatives: ["фіксація"] }
lookup('коміт', 'uk');   // → { en: "commit", category: "git-vcs" }
```

### Як Python-пакет (майбутнє)

```python
from ua_tech_glossary import glossary
glossary.lookup("deploy")       # → {"preferred": "розгортання", ...}
glossary.reverse("деплой")      # → {"en": "deploy", "note": "розмовний варіант"}
```

---

## Брейншторм: додаткові ідеї

### Автоматичний збір з open-source

- **GitHub Search API** — шукати `.po` файли з `Language: uk` по великих репо
- **Weblate API** — багато open-source проєктів використовують Weblate для перекладів
- **Transifex/Crowdin** — публічні проєкти мають доступні переклади

### Валідація через реальне вживання

- **DOU.ua парсинг** — статті та коментарі як корпус реального вживання
- **Stack Overflow uk** — питання/відповіді з перекладеною термінологією
- **Telegram чати** (UA Dev, Python UA тощо) — фактичне вживання

### Генерація

- **Зворотний індекс** uk→en автоматично з основного
- **Словник суфіксів/морфології** — "комітити" (дієслово від "коміт"), "задеплоїти"
- **Frequency map** — які терміни найчастіше шукають (Google Trends UA)

### Якість

- **Consistency checker** — перевіряє чи в одному проєкті один термін перекладений однаково
- **Conflict detector** — знаходить терміни де різні джерела суперечать один одному
- **Coverage tracker** — які категорії добре покриті, які порожні

### Спільнота

- **GitHub Discussions** для голосування по спірних термінах
- **Monthly digest** — нові/змінені терміни за місяць
- **Badge** для проєктів: "Uses ua-tech-glossary"

---

## Швидкий старт для контрибʼюторів

```bash
git clone https://github.com/edocltd/ua-tech-glossary.git
cd ua-tech-glossary

# Перевірити глосарій
python scripts/validate_glossary.py

# Додати термін — редагувати відповідний YAML в glossary/
# Створити PR з описом джерел та обґрунтуванням
```

---

## Дорожня карта

### v0.1.0 — Фундамент
- [ ] Схема запису терміну (YAML)
- [ ] 100 базових термінів з джерелами
- [ ] Парсер Microsoft TBX
- [ ] Валідація YAML
- [ ] CI/CD пайплайн

### v0.2.0 — Розширення
- [ ] Парсер PO-файлів (KDE, GNOME, Mozilla)
- [ ] 500+ термінів
- [ ] Зворотний індекс uk→en
- [ ] JSON + CSV дистрибуція

### v0.3.0 — Інтеграція
- [ ] npm-пакет
- [ ] PyPI-пакет
- [ ] Інтеграція з repo-translator
- [ ] Веб-інтерфейс для пошуку

### v1.0.0 — Зрілість
- [ ] 2000+ термінів
- [ ] REST API
- [ ] Автоматичне оновлення з джерел
- [ ] Consistency checker для зовнішніх проєктів

---

## Ліцензія

MIT — вільне використання, модифікація та розповсюдження.

---

Створено [@edocltd](https://github.com/edocltd)
