# UA Administrative Codes

> **[Read in English](README.md)**

Довідник адміністративно-територіальних кодів України (КОАТУУ та КАТОТТГ)

Публічний довідник адміністративно-територіальних кодів України: КОАТУУ (застарілий, але потрібний для історичних даних) та КАТОТТГ (чинний, діє з 2020). Містить як активні, так і неактивні (скасовані/перейменовані) коди — це критично для роботи з історичними даними.

[![Sponsored by automoto.ai](https://img.shields.io/badge/Sponsored%20by-automoto.ai-blue)](https://automoto.ai)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightblue.svg)](https://creativecommons.org/licenses/by/4.0/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18863103.svg)](https://doi.org/10.5281/zenodo.18863103)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0005--5463--6981-green.svg)](https://orcid.org/0009-0005-5463-6981)
[![Wikidata](https://img.shields.io/badge/Wikidata-Q138567135-006699.svg)](https://www.wikidata.org/wiki/Q138567135)

> **Застереження**: Це НЕ офіційний державний реєстр. Набір даних зібрано з публічних джерел і він не пов'язаний з жодним державним органом України.

---

## Огляд

КОАТУУ (Класифікатор об'єктів адміністративно-територіального устрою України) — застаріла система класифікації адміністративно-територіальних одиниць. КАТОТТГ (Класифікатор адміністративно-територіальних одиниць та територій територіальних громад) — чинна система, запроваджена у 2020 році. Цей набір даних надає структуровані, машинозчитувані дані для обох систем.

| Атрибут | Значення |
| --- | --- |
| Записів КОАТУУ | ~48 700 |
| Записів КАТОТТГ | ~31 993 |
| Рівні ієрархії | 1–5 |
| Регіони (області + спеціальні одиниці) | 27 |
| Активні + неактивні коди | так |
| Формати файлів | Apache Parquet (Snappy), CSV |
| Розповсюдження | GitHub Releases |

---

## Опис набору даних

### Файли

| Файл | Опис | Рядків | Формат коду |
| --- | --- | --- | --- |
| `koatuu.csv` / `koatuu.parquet` | Застарілий класифікатор (ДК 014-97) | ~48 700 | 10-значний числовий (напр. `0100000000`) |
| `katottg.csv` / `katottg.parquet` | Чинний класифікатор (з 2020) | ~31 993 | З префіксом UA (напр. `UA01020010010075540`) |

### Рівні ієрархії

| Рівень | Опис | Прибл. кількість |
| --- | --- | --- |
| 1 | Область / Автономна Республіка / Місто спеціального статусу | 27 |
| 2 | Район / Місто обласного значення | ~740 |
| 3 | Рада / Район міста / Група смт | ~12 900 |
| 4 | Населений пункт (село, селище, район міста тощо) | ~35 000 |
| 5 | Підрозділ (рідко) | різна |

### Категорії населених пунктів

| Код | Назва | Прибл. кількість |
| --- | --- | --- |
| С | село | ~33 600 |
| Щ | селище | ~1 370 |
| Т | селище міського типу | ~930 |
| М | місто | ~460 |
| Р | район у місті | ~120 |

### Схема

Обидва набори даних використовують одну й ту саму схему з 11 колонок:

| Колонка | Тип | Опис |
| --- | --- | --- |
| `code` | string | Код класифікатора (КОАТУУ: 10-значний числовий; КАТОТТГ: з префіксом UA) |
| `name` | string | Назва адміністративної одиниці (українською) |
| `level` | integer | Рівень ієрархії (1–5) |
| `region` | string | Назва області |
| `full_address` | string | Повний ієрархічний шлях |
| `parent_code` | string | Код батьківського елемента |
| `district` | string | Назва району |
| `council` | string | Назва ради |
| `category` | string | Код категорії населеного пункту (С/Щ/Т/М/Р) |
| `category_name` | string | Назва категорії (українською) |
| `settlement` | string | Назва населеного пункту (допоміжне) |

Повна схема з обмеженнями: [`schema/schema.json`](schema/schema.json) | [`schema/schema.uk.md`](schema/schema.uk.md)

---

## Особливості даних

- Містить **КОАТУУ** (10-значні коди, застаріла система) та **КАТОТТГ** (коди з префіксом UA, чинна система з 2020)
- Включає як **активні, так і скасовані** коди (критично для історичних даних)
- Ієрархічна структура: **область → район → громада → населений пункт**
- Зібрано з **публічних джерел** (data.gov.ua та інші офіційні публікації) та доповнено вручну

---

## Джерела

- **data.gov.ua** — основне джерело класифікаторів КОАТУУ та КАТОТТГ
- **Державна служба статистики України** — офіційний класифікатор КОАТУУ (ДК 014-97)
- Див. [`docs/METHODOLOGY.uk.md`](docs/METHODOLOGY.uk.md) для деталей.

---

## Завантаження

Дані розповсюджуються у форматах **Apache Parquet (Snappy)** та **CSV** через [GitHub Releases](https://github.com/mykhailoklimnyk/ua-administrative-codes/releases). Файли даних НЕ зберігаються в Git-репозиторії.

---

## Використання

### Python

```python
import pandas as pd

# Завантаження КОАТУУ
df_koatuu = pd.read_csv("koatuu.csv", dtype={"code": str, "parent_code": str})

# Завантаження КАТОТТГ
df_katottg = pd.read_csv("katottg.csv", dtype={"code": str, "parent_code": str})

# З Parquet (рекомендовано)
df_koatuu = pd.read_parquet("koatuu.parquet")
df_katottg = pd.read_parquet("katottg.parquet")

# Фільтр за рівнем
oblasts = df_koatuu[df_koatuu["level"] == 1]
settlements = df_koatuu[df_koatuu["level"] == 4]

# Села
villages = df_koatuu[df_koatuu["category"] == "С"]
```

### R

```r
library(readr)

df_koatuu <- read_csv("koatuu.csv", col_types = cols(
  code = col_character(),
  parent_code = col_character()
))

df_katottg <- read_csv("katottg.csv", col_types = cols(
  code = col_character(),
  parent_code = col_character()
))
```

---

## Якість даних

- Набір включає як активні, так і неактивні коди
- Див. [`docs/DATA_QUALITY_REPORT.uk.md`](docs/DATA_QUALITY_REPORT.uk.md) для повної оцінки якості

---

## Цитування

Якщо ви використовуєте цей набір даних у дослідженнях або публікаціях, будь ласка, цитуйте:

```text
Klimnyk, M. (2026). UA Administrative Codes: Ukrainian Administrative-Territorial
Classification Codes (KOATUU & KATOTTG).
https://doi.org/10.5281/zenodo.18863103
```

Машинозчитувані метадані для цитування: [`CITATION.cff`](CITATION.cff).

---

## Ліцензія

[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE)

Базові класифікатори (КОАТУУ, КАТОТТГ) є публічно доступними стандартами. Цей набір даних — включаючи структурну нормалізацію та документацію — надається на умовах CC BY 4.0.

---

## Спонсор

Цей проєкт спонсорується **[automoto.ai](https://automoto.ai)**.

---

## Автор

### Михайло Климнюк

- Сайт: [klimnyk.dev](https://klimnyk.dev)
- GitHub: [@mykhailoklimnyk](https://github.com/mykhailoklimnyk)
- ORCID: [0009-0005-5463-6981](https://orcid.org/0009-0005-5463-6981)
- Email: [mykhailo.klimnyk@gmail.com](mailto:mykhailo.klimnyk@gmail.com)
