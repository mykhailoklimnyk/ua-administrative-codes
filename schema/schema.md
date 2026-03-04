# Schema Documentation

> **[Читати українською](schema.uk.md)**

This document describes the structure of the KOATUU and KATOTTG dataset records. Both datasets share the same 11-column schema.

**Files**: `koatuu.csv` / `koatuu.parquet` and `katottg.csv` / `katottg.parquet`
**Encoding**: UTF-8 (CSV)
**Separator**: comma (`,`)
**Quote character**: `"` (standard CSV quoting)
**Header row**: yes (row 1)
**Total data rows**: ~48,700 (KOATUU), ~31,993 (KATOTTG)
**Distribution**: Apache Parquet (Snappy) + CSV via GitHub Releases

---

## Columns

### `code`

| Property | Value |
| --- | --- |
| Type | string |
| Required | yes |
| Pattern | `^(\d{10}\|UA\d{17})$` |
| Primary key | yes |

The administrative-territorial classification code. Must always be treated as a string — not as an integer.

- **KOATUU**: 10-digit numeric code, zero-padded (e.g., `0100000000`). The code encodes the administrative hierarchy through its digit groups:
  - Positions 1–2: oblast/republic number
  - Positions 3–5: raion or city number within the oblast
  - Positions 6–7: council number within the raion
  - Positions 8–10: settlement number within the council (000 = the council itself)
- **KATOTTG**: UA-prefixed alphanumeric code (e.g., `UA01020010010075540`)

**Examples**: `0100000000` (KOATUU — Autonomous Republic of Crimea), `8000000000` (KOATUU — Kyiv), `UA01020010010075540` (KATOTTG)

---

### `name`

| Property | Value |
| --- | --- |
| Type | string |
| Required | yes |
| Language | Ukrainian (Cyrillic) |

The official Ukrainian name of the administrative unit as recorded in the classifier.

**Examples**: `Автономна Республіка Крим м. Сімферополь`, `Сімферополь`, `Київ`

---

### `level`

| Property | Value |
| --- | --- |
| Type | integer |
| Required | yes |
| Values | 1, 2, 3, 4, 5 |

The administrative hierarchy level.

| Level | Description | Approx. Count |
| --- | --- | --- |
| 1 | Oblast, Autonomous Republic, or Special-status city (Kyiv, Sevastopol) | 27 |
| 2 | Raion (district) or City of oblast significance | ~740 |
| 3 | Council (rada), city district group, or administrative grouping node | ~12,900 |
| 4 | Individual settlement: village, town, urban-type settlement, city, city district | ~35,000 |
| 5 | Sub-settlement unit (rare) | varies |

---

### `region`

| Property | Value |
| --- | --- |
| Type | string |
| Required | no |

The name of the level-1 unit (oblast or autonomous republic) that this administrative unit belongs to. Repeated for all units within the same oblast.

**Examples**: `Вінницька область`, `Автономна Республіка Крим м. Сімферополь`, `м. Київ`

---

### `full_address`

| Property | Value |
| --- | --- |
| Type | string |
| Required | no |

A space-separated concatenation of names from the top-level unit down to this unit, forming a human-readable hierarchical path.

**Example**: `Автономна Республіка Крим м. Сімферополь Сімферополь Залізничний`

Useful for free-text search and display. Not a normalized address format.

---

### `parent_code`

| Property | Value |
| --- | --- |
| Type | string |
| Required | no |
| Foreign key | references `code` in the same table |

The classification code of the direct parent unit in the hierarchy. Empty for level-1 units (they have no parent).

Used to reconstruct the full hierarchy tree programmatically.

---

### `district`

| Property | Value |
| --- | --- |
| Type | string |
| Required | no |

The name of the raion (district) for this unit.

---

### `council`

| Property | Value |
| --- | --- |
| Type | string |
| Required | no |

The name of the council (рада) for this unit. Populated primarily for level-3 and level-4 units.

---

### `category`

| Property | Value |
| --- | --- |
| Type | string |
| Required | no |
| Allowed values | `С`, `Щ`, `Т`, `М`, `Р`, or empty |

Single-character code indicating the type of settlement. Only populated for actual settlements. Administrative grouping nodes have an empty category.

| Code | Ukrainian | English | Approx. Count |
| --- | --- | --- | --- |
| `С` | село | village | ~33,600 |
| `Щ` | селище | settlement | ~1,370 |
| `Т` | селище міського типу | urban-type settlement (SMT) | ~930 |
| `М` | місто | city or town | ~460 |
| `Р` | район у місті | city district | ~120 |
| *(empty)* | — | administrative node (no settlement) | ~12,200 |

---

### `category_name`

| Property | Value |
| --- | --- |
| Type | string |
| Required | no |

The full Ukrainian name corresponding to the `category` code.

| category | category_name |
| --- | --- |
| `С` | `село` |
| `Щ` | `селище` |
| `Т` | `селище міського типу` |
| `М` | `місто` |
| `Р` | `район у місті` |

---

### `settlement`

| Property | Value |
| --- | --- |
| Type | string |
| Required | no |

A supplementary settlement name field. Use `name` as the primary settlement name.

---

## Known Issues

1. **Crimea records**: Administrative units for Crimea (codes beginning with `01`) reflect the pre-2014 administrative structure.

2. **Post-2020 reform**: The KOATUU dataset reflects the historical structure. The 2020 administrative reform introduced KATOTTG, a new classification system with different territorial boundaries. The KATOTTG dataset reflects the current structure.

---

## Loading Notes

When loading the CSV, always specify:

- `code` and `parent_code` as string/character type (not integer)
- File encoding as UTF-8
