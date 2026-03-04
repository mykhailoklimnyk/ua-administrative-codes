# Журнал змін

> **[Read in English](CHANGELOG.md)**

Усі помітні зміни в цьому наборі даних документуються в цьому файлі.

Формат базується на [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Версіювання відповідає [Semantic Versioning](https://semver.org/), адаптованому для даних:

- **MAJOR**: зміни схеми, що порушують сумісність (видалення, перейменування, зміна типів колонок)
- **MINOR**: нові колонки або значні додавання даних
- **PATCH**: виправлення даних, виправлення документації

---

## [Unreleased]

---

## [0.1.0] — 2026-03-04

### Додано

- Початковий пре-реліз набору даних КОАТУУ з ~48 700 адміністративно-територіальними одиницями
- Набір даних КАТОТТГ з ~31 993 адміністративно-територіальними одиницями (чинна система з 2020)
- Ієрархічна структура: область (27), район/місто (~740), рада/група (~12 900), населений пункт (~35 000)
- Коди та назви категорій населених пунктів (С, Щ, Т, М, Р)
- Зв'язки батько-нащадок через колонку `parent_code`
- Повний ієрархічний шлях у колонці `full_address`
- Розповсюдження у форматах Apache Parquet (Snappy) та CSV через GitHub Releases
- Дескриптор Frictionless Data Package (`datapackage.json`)
- JSON Schema Draft-07 (`schema/schema.json`)
- Двомовна документація схеми (EN: `schema/schema.md`, UK: `schema/schema.uk.md`)
- Двомовний звіт про якість даних (EN: `docs/DATA_QUALITY_REPORT.md`, UK: `docs/DATA_QUALITY_REPORT.uk.md`)
- Двомовна документація методології (EN: `docs/METHODOLOGY.md`, UK: `docs/METHODOLOGY.uk.md`)
- CITATION.cff для машинозчитуваного цитування
- Метадані для Zenodo (`.zenodo.json`)
- CodeMeta дескриптор (`codemeta.json`)

---

[Unreleased]: https://github.com/mykhailoklimnyk/ua-administrative-codes/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/mykhailoklimnyk/ua-administrative-codes/releases/tag/v0.1.0
