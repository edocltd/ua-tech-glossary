<p align="center">
  <h1 align="center">🇺🇦 ua-tech-glossary</h1>
  <p align="center">
    <strong>Відкритий англо-український глосарій IT-термінів</strong><br>
    Open English→Ukrainian IT terminology glossary
  </p>
  <p align="center">
    <a href="README.md">English</a> · 
    <a href="#-як-використовувати">Використання</a> · 
    <a href="#-додати-термін">Додати термін</a> · 
    <a href="#-повідомити-про-помилку">Знайшов помилку?</a> · 
    <a href="#-проголосувати-за-переклад">Голосування</a>
  </p>
</p>

---

**2995 термінів** · **11 категорій** · **YAML-формат** · **Живі переклади**

Перший переклад — як реально кажуть IT-шники в Україні (баг, деплой, коміт, фіча).
Альтернативи — формальні стандартні варіанти (помилка, розгортання, фіксація, функціонал).

---

## 📖 Як використовувати

### Людям — просто читати

**📋 Зручні таблиці** — відкрий будь-який файл у [`glossary/md/`](glossary/md/) і переглядай терміни як таблицю:

| EN | UK | Альтернативи | Статус |
|---|---|---|---|
| firewall | файрвол | міжмережевий екран, брандмауер | ✅ |
| deploy | деплой | розгортання | 🔍 |

Категорії: [general](glossary/md/general.md) · [dev](glossary/md/dev.md) · [security](glossary/md/security.md) · [networking](glossary/md/networking.md) · [hardware](glossary/md/hardware.md) · [databases](glossary/md/databases.md) · [ui-ux](glossary/md/ui-ux.md) · [cloud](glossary/md/cloud.md) · [ai-ml](glossary/md/ai-ml.md) · [devops-ci](glossary/md/devops-ci.md) · [git-vcs](glossary/md/git-vcs.md)

**🔍 Локальний пошук** — знайди будь-який термін англійською чи українською:

```bash
python scripts/search.py firewall
#  ✅ [security    ] firewall                 → файрвол  alt: міжмережевий екран, брандмауер

python scripts/search.py деплой
#  🔍 [devops-ci   ] deployment               → деплой  alt: розгортання

python scripts/search.py --category dev pattern
#  (пошук тільки в категорії dev)
```

**🔄 Оновити MD після змін** — якщо змінив будь-який YAML-файл, перегенеруй таблиці:

```bash
python scripts/generate_md.py
```

**📦 Raw YAML** — для інтеграції у свій проєкт використовуй файли з `glossary/`:

```yaml
- en: firewall
  uk: файрвол
  uk_alt: [міжмережевий екран, брандмауер]
  status: approved
  category: security
```

### Розробникам — підключити до проєкту

```bash
# Як git submodule
git submodule add https://github.com/edocltd/ua-tech-glossary.git glossary

# Або просто скачати потрібний файл
curl -O https://raw.githubusercontent.com/edocltd/ua-tech-glossary/main/glossary/dev.yaml
```

**Парсинг у Python:**
```python
import yaml

with open('glossary/dev.yaml') as f:
    terms = yaml.safe_load(f)

lookup = {t['en']: t['uk'] for t in terms}
print(lookup['deploy'])  # деплой
```

**Парсинг у JavaScript:**
```javascript
import { readFileSync } from 'fs';
import { parse } from 'yaml';

const terms = parse(readFileSync('glossary/dev.yaml', 'utf8'));
const lookup = Object.fromEntries(terms.map(t => [t.en, t.uk]));
console.log(lookup['deploy']); // деплой
```

### Інтеграція з іншими інструментами

| Інструмент | Як підключити |
|---|---|
| **Локалізація ПЗ** | Імпортуй YAML → генеруй `.po`, `.json`, `.xliff` |
| **IDE плагіни** | Автокомпліт перекладів з YAML-файлів |
| **CI/CD** | Перевіряй переклади в PR через `scripts/validate.py` |
| **Веб-додаток** | REST API зі статичного хостингу YAML → JSON |

---

## ➕ Додати термін

> **Не знайшов потрібний термін? Додай його за 2 хвилини!**

### Спосіб 1: Через Issue (найпростіше)

1. Відкрий [New Issue](../../issues/new?template=new-term.md&labels=new-term)
2. Заповни: EN термін, твій варіант перекладу, категорію
3. Спільнота обговорить і додасть

### Спосіб 2: Через Pull Request

1. Форкни репозиторій
2. Додай запис у відповідний файл `glossary/{category}.yaml`:
   ```yaml
   - en: your term
     uk: твій переклад
     status: review
     category: dev
   ```
3. Створи PR з описом, чому саме такий переклад

**Правила:**
- `en` — lowercase (крім абревіатур: API, HTTP)
- `uk` — живий переклад як перший, формальний в `uk_alt`
- `status: review` для нових записів
- Один термін = один запис (без дублів)

---

## 🐛 Повідомити про помилку

> **Знайшов неточний переклад? Це нормально — глосарій живий!**

1. Відкрий [New Issue](../../issues/new?template=fix-translation.md&labels=fix-translation)
2. Вкажи: EN термін, поточний UK переклад, правильний варіант
3. Або подай PR з виправленням напряму

Типові помилки:
- ❌ Переклад не відповідає EN терміну (зсув з PDF-парсингу)
- ❌ Формальний переклад замість живого (або навпаки)
- ❌ Обрізаний переклад ("безперервність бізнесу та" замість повного)
- ❌ Нерелевантна альтернатива від Multitran

---

## 🗳 Проголосувати за переклад

> **Не згоден з перекладом? Запропонуй свій варіант!**

### Як працює голосування

1. Знайди або створи [Issue з лейблом `term-review`](../../issues?q=label:term-review)
2. Запропонуй свій варіант перекладу в коментарі
3. Проголосуй 👍/👎 за варіанти інших
4. Варіант з найбільшою підтримкою стає `uk`, інші → `uk_alt`

### Коли голосувати?

- Коли є кілька рівноправних варіантів (наприклад: "репозиторій" vs "сховище" vs "репо")
- Коли живий варіант суперечить формальному
- Коли новий термін ще не має усталеного перекладу

**Статуси:**
| Статус | Значення |
|---|---|
| `review` | Новий, потребує перевірки спільнотою |
| `approved` | Підтверджений (Multitran або голосуванням) |
| `deprecated` | Застарілий, замінений іншим |

---

## 📁 Структура проєкту

```
ua-tech-glossary/
├── glossary/
│   ├── _schema.yaml          # Схема записів
│   ├── general.yaml           # Загальні терміни (2102)
│   ├── git-vcs.yaml           # Git та VCS терміни (15)
│   ├── dev.yaml               # Розробка, мови, патерни (316)
│   ├── security.yaml          # Кібербезпека, криптографія (149)
│   ├── hardware.yaml          # Залізо, пам'ять, периферія (107)
│   ├── networking.yaml        # Мережі, протоколи (94)
│   ├── ui-ux.yaml             # Інтерфейс, дизайн (95)
│   ├── databases.yaml         # Бази даних, SQL (64)
│   ├── cloud.yaml             # Хмари, віртуалізація (22)
│   ├── ai-ml.yaml             # ШІ, машинне навчання (18)
│   ├── devops-ci.yaml         # DevOps, CI/CD (13)
│   └── md/                    # 📋 MD-таблиці для перегляду (автогенерація)
├── docs/
│   └── sources.md             # Реєстр джерел
├── scripts/
│   ├── search.py              # 🔍 Пошук термінів по EN/UK
│   ├── generate_md.py         # 🔄 Генерація MD-таблиць з YAML
│   ├── verify_multitran.py    # Верифікація через Multitran
│   └── scrape_multitran.py    # Скрапер Multitran (локальний запуск)
├── .github/
│   └── ISSUE_TEMPLATE/
│       ├── new-term.md
│       └── fix-translation.md
├── README.md                  # English
├── README.uk.md               # Українська (цей файл)
├── CONTRIBUTING.md            # How to contribute (English)
├── CONTRIBUTING.uk.md         # Як долучитися (Українська)
└── LICENSE
```

---

## 📊 Статистика

| Категорія | Записів | Approved |
|---|---|---|
| general | 2102 | 943 |
| dev | 316 | 48 |
| security | 149 | 39 |
| hardware | 107 | 44 |
| ui-ux | 95 | 21 |
| networking | 94 | 25 |
| databases | 64 | 23 |
| cloud | 22 | — |
| ai-ml | 18 | — |
| git-vcs | 15 | 15 |
| devops-ci | 13 | — |
| **Разом** | **2995** | **1158** |

---

## 🏗 Джерела

Повний реєстр: [`docs/sources.md`](docs/sources.md)

Основні: Microsoft Glossary (SNTT/Lviv Polytechnic), 2 словники з кібербезпеки, naurok.com.ua, Lenovo Glossary, Wikipedia CS/Graphics/Video glossaries, awesome-developer-dictionary, Wiktionary.

Верифікація: [Multitran](https://www.multitran.com) EN→UK IT category (40k+ entries).

---

## 📜 Ліцензія

[MIT](LICENSE) — вільне використання, модифікація та розповсюдження.

---

## 🤝 Як долучитися

Детально: [`CONTRIBUTING.uk.md`](CONTRIBUTING.uk.md) | [English](CONTRIBUTING.md)

**Коротко:**
1. 🐛 **Знайшов помилку** → [Issue](../../issues/new?labels=fix-translation)
2. ➕ **Додати термін** → [Issue](../../issues/new?labels=new-term) або PR
3. 🗳 **Голосувати** → [Issues: term-review](../../issues?q=label:term-review)
4. 💻 **Код/скрипти** → PR з описом

---

<p align="center">
  <sub>Створено для української IT-спільноти 🇺🇦</sub>
</p>
