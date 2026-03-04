# Data Quality Report

> **[Читати українською](DATA_QUALITY_REPORT.uk.md)**

**Dataset**: ua-administrative-codes (`koatuu.csv` / `koatuu.parquet`, `katottg.csv` / `katottg.parquet`)
**Version**: 0.1.0
**Date**: 2026-03-04
**Author**: Mykhailo Klimnyk

---

## Summary

| Metric | Value |
| --- | --- |
| KOATUU total records | ~48,700 |
| KATOTTG total records | ~31,993 |
| Records with empty `name` | 0 |
| Records with empty `code` | 0 |
| Invalid `code` format | 0 |
| Invalid `level` values | 0 |
| Invalid `category` codes | 0 |

Overall quality is **high** for the core identifier and hierarchy fields.

---

## KOATUU Record Counts by Level

| Level | Description | Records |
| --- | --- | --- |
| 1 | Oblast / Autonomous Republic / Special city | 27 |
| 2 | Raion / City of oblast significance | ~740 |
| 3 | Council / Administrative group | ~12,900 |
| 4 | Settlement | ~35,000 |

---

## Settlement Category Coverage (KOATUU)

| Category | Name | Records |
| --- | --- | --- |
| С | село (village) | ~33,600 |
| Щ | селище (settlement) | ~1,370 |
| Т | селище міського типу (SMT) | ~930 |
| М | місто (city/town) | ~460 |
| Р | район у місті (city district) | ~120 |
| *(empty)* | Administrative node | ~12,200 |

---

## KATOTTG Record Counts by Level

| Level | Description | Records |
| --- | --- | --- |
| 1 | Oblast / Autonomous Republic / Special city | 27 |
| 2 | Raion | ~136 |
| 3 | Hromada (amalgamated community) | ~1,470 |
| 4 | Settlement | ~30,360 |

---

## Settlement Category Coverage (KATOTTG)

| Category | Name | Records |
| --- | --- | --- |
| С | село (village) | ~26,200 |
| Щ | селище (settlement) | ~890 |
| Т | селище міського типу (SMT) | ~880 |
| М | місто (city/town) | ~460 |
| Р | район у місті (city district) | ~120 |
| *(empty)* | Administrative node | ~3,440 |

---

## Known Issues

### Issue 1: Crimea Records

**Severity**: Low (data is accurate for its context)

**Description**: Records with codes starting with `01` represent the Autonomous Republic of Crimea and Sevastopol as they existed in the KOATUU classifier before 2014. These records are present and structurally valid.

---

### Issue 2: Post-2020 Reform Not Reflected in KOATUU

**Severity**: Low (expected by design)

**Description**: Ukraine's 2020 administrative reform significantly reorganized raions and created amalgamated hromadas. The KOATUU classifier predates this reform and reflects the historical administrative structure. Users needing current administrative boundaries should use the KATOTTG dataset instead.

**Impact**: Raion names and boundaries in KOATUU do not match the current raion structure introduced in July 2020.

---

### Issue 3: `full_address` Field Contains Spaces, Not Structured Separators

**Severity**: Informational

**Description**: The `full_address` field concatenates names with a single space. Since names themselves may contain spaces, this field cannot be reliably parsed back into individual components. It is intended for display and search purposes only.

**Recommendation**: Use `parent_code` and programmatic tree traversal for structural hierarchy queries.

---

## Validation Checks Performed

| Check | Result |
| --- | --- |
| All KOATUU `code` values match pattern `^[0-9]{10}$` | PASS |
| All KATOTTG `code` values match pattern `^UA[0-9]{17}$` | PASS |
| All `level` values in {1, 2, 3, 4} | PASS |
| All `category` values in {С, Щ, Т, М, Р, ""} | PASS |
| All `parent_code` values either empty or reference a valid `code` | PASS |
| No duplicate `code` values | PASS |
| Encoding is valid UTF-8 | PASS |
