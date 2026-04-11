# Sources Registry

All sources used for building the ua-tech-glossary.

## Primary Sources (imported)

| ID | Name | Type | Entries | URL/Reference |
|---|---|---|---|---|
| `ms-glossary` | Англійсько-український глосарій виробів Microsoft® (СловоСвіт №10) | PDF, 208 p. | ~1618 | ТК СНТТ, Львівська політехніка, 2017 |
| `cyber-dict-1` | Англо-український словник з кібербезпеки | PDF, 380 p. | ~1703 | Dmitrakovich et al., 2022 |
| `cyber-dict-2` | Англо-український глосарій термінів ІТ-технологій та кібербезпеки | PDF, 266 p. | ~389 | Palchevska, Dobrovolska et al., 2025 |
| `naurok` | Англо-український словник комп'ютерних термінів | Web page | ~335 | [naurok.com.ua](https://naurok.com.ua/anglo-ukra-nskiy-slovnik-komp-yuternih-terminiv-84543.html), Третяк М.О., 2011 |

## Reference Sources (for verification)

| ID | Name | Type | URL |
|---|---|---|---|
| `multitran` | Multitran EN→UK, IT category (sc=138) | Online dict | [multitran.com](https://www.multitran.com/m.exe?a=110&l1=1&l2=33&sc=138) |
| `e2u` | Англо-український словник e2u | Online dict | [e2u.org.ua](https://e2u.org.ua) |
| `dict-uk` | brown-uk/dict_uk morphological dictionary | GitHub | [github.com/brown-uk/dict_uk](https://github.com/brown-uk/dict_uk) |
| `grac` | ГРАК — Генеральний регіонально анотований корпус | Corpus | [sketch.uacorpus.org](https://sketch.uacorpus.org) |

## Notes

- `ms-glossary`: Two-column layout (EN term + definition → UK term + definition). Parsed with pdftotext -layout, regex term detection.
- `cyber-dict-1`: Two-column dictionary, format `en term – uk translation # definition`. Parsed with pdfplumber column splitting.
- `cyber-dict-2`: Two-column encyclopedic glossary with bold headings. Lower extraction quality due to complex layout.
- `naurok`: HTML table with 3 columns (EN / UK / RU). Only UK column used.
- `multitran`: 40,410 IT entries available. Not mass-imported due to unclear licensing. Use for verification. Local scraper: `scripts/scrape_multitran.py`.
