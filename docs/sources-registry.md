# Реєстр джерел

Повний перелік джерел з яких збирається термінологія.

## Статус

| Позначка | Значення |
|----------|----------|
| ✅ | Інтегровано, парсер готовий |
| 🔄 | В процесі інтеграції |
| 📋 | Заплановано |
| ❓ | Потребує дослідження доступності |

## Автоматичні джерела (парсинг)

| # | Джерело | Формат | URL | ~Термінів | Ліцензія | Статус |
|---|---------|--------|-----|-----------|----------|--------|
| 1 | Microsoft Terminology | TBX | [learn.microsoft.com](https://learn.microsoft.com/en-us/globalization/reference/microsoft-language-resources) | 15K+ | Free to use | 📋 |
| 2 | termic.me (MS alt) | Web search | [termic.me](https://termic.me) | 15K+ | Free search | 📋 |
| 3 | KDE l10n uk | PO | [l10n.kde.org](https://l10n.kde.org/) | 5K+ | GPL | 📋 |
| 4 | GNOME l10n uk | PO | [l10n.gnome.org](https://l10n.gnome.org/languages/uk/) | 5K+ | GPL | 📋 |
| 5 | Mozilla/Firefox uk | PO | [pontoon.mozilla.org](https://pontoon.mozilla.org/uk/) | 3K+ | MPL | 📋 |
| 6 | LibreOffice uk | PO | [translations.documentfoundation.org](https://translations.documentfoundation.org/) | 10K+ | MPL | 📋 |
| 7 | Wikipedia uk (tech) | MediaWiki API | [uk.wikipedia.org](https://uk.wikipedia.org/) | varies | CC-BY-SA | 📋 |
| 8 | Weblate public projects | API | [weblate.org](https://hosted.weblate.org/) | varies | varies | ❓ |

## Довідкові джерела (ручне використання)

| # | Джерело | Тип | URL | Статус |
|---|---------|-----|-----|--------|
| 9 | ДСТУ 2481:2006 | Стандарт | Потребує покупки/бібліотеки | ❓ |
| 10 | ДСТУ ISO/IEC 2382 | Стандарт | Потребує покупки/бібліотеки | ❓ |
| 11 | СУМ (Словник укр. мови) | Словник | [sum.in.ua](https://sum.in.ua/) | 📋 |
| 12 | Горох (IT-словник) | Спільнота | [goroh.pp.ua](https://goroh.pp.ua/) | ❓ |
| 13 | e2u.org.ua | Словник | [e2u.org.ua](https://e2u.org.ua/) | Англо-український словник, пошук з підсвіткою | 📋 |
| 14 | brown-uk/dict_uk | Морфологічний словник | [github.com/brown-uk/dict_uk](https://github.com/brown-uk/dict_uk/) | Словоформи, леми, теги — для валідації правопису та морфології термінів | 📋 |

## Корпуси реального вживання

| # | Джерело | Тип | URL | Примітка |
|---|---------|-----|-----|---------|
| 15 | DOU.ua | Статті/коментарі | [dou.ua](https://dou.ua/) | Фактичне вживання в UA IT |
| 16 | ГРАК (корпус укр. мови) | Корпус | [sketch.uacorpus.org](https://sketch.uacorpus.org/) | Частотність вживання термінів у реальних текстах |
| 17 | Наші проєкти | Глосарії | claude-howto, repo-translator | TRANSLATION_NOTES.md |
| 18 | Telegram UA Dev чати | Розмовне | Різні | Потребує ручного збору |

## Як додати нове джерело

Див. [proposals/README.md](../proposals/README.md)
