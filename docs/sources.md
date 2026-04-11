# Sources Registry / Реєстр джерел

All sources used for building the glossary.

## Primary Sources (imported)

| ID | Name | Type | ~Entries | Reference |
|---|---|---|---|---|
| `ms-glossary` | Англійсько-український глосарій виробів Microsoft® (СловоСвіт №10) | PDF, 208 p. | ~1618 | ТК СНТТ, Львівська політехніка, 2017 |
| `cyber-dict-1` | Англо-український словник з кібербезпеки | PDF, 380 p. | ~1703 | Dmitrakovich et al., 2022 |
| `cyber-dict-2` | Англо-український глосарій термінів ІТ та кібербезпеки | PDF, 266 p. | ~389 | Palchevska, Dobrovolska et al., 2025 |
| `naurok` | Англо-український словник комп'ютерних термінів | Web | ~335 | [naurok.com.ua](https://naurok.com.ua/anglo-ukra-nskiy-slovnik-komp-yuternih-terminiv-84543.html) |
| `lenovo` | Lenovo IT Glossary | Web | ~166 | [lenovo.com/in/en/glossary](https://www.lenovo.com/in/en/glossary/) |
| `wiki-cs` | Wikipedia: Glossary of computer science | Web | ~80 | [en.wikipedia.org](https://en.wikipedia.org/wiki/Glossary_of_computer_science) |
| `wiki-graphics` | Wikipedia: Glossary of computer graphics | Web | ~25 | [en.wikipedia.org](https://en.wikipedia.org/wiki/Glossary_of_computer_graphics) |
| `wiki-video` | Wikipedia: Glossary of video terms | Web | ~15 | [en.wikipedia.org](https://en.wikipedia.org/wiki/Glossary_of_video_terms) |
| `awesome-dict` | awesome-developer-dictionary | GitHub | ~120 | [github.com/ephraimduncan](https://github.com/ephraimduncan/awesome-developer-dictionary) |
| `wiktionary` | Wiktionary: Glossary of computer programming | Web | ~20 | [en.wiktionary.org](https://en.wiktionary.org/wiki/Appendix:Glossary_of_computer_programming) |

## Verification Sources

| ID | Name | Type | Reference |
|---|---|---|---|
| `multitran` | Multitran EN→UK, IT category (sc=138) | Online dictionary | [multitran.com](https://www.multitran.com/m.exe?a=110&l1=1&l2=33&sc=138) |
| `e2u` | Англо-український словник e2u | Online dictionary | [e2u.org.ua](https://e2u.org.ua) |

## Notes

- **Multitran**: 1145 terms verified by point search (`scripts/verify_multitran.py`). Mass parsing not possible without session cookies.
- **PDF sources**: two-column parsing via `pdftotext -layout` and `pdfplumber`. Residual column alignment errors possible.
- **Living translations**: 985 terms translated to "living" IT Ukrainian from a custom dictionary (баг, деплой, коміт instead of помилка, розгортання, фіксація).
