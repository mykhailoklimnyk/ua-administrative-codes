# Methodology

> **[Читати українською](METHODOLOGY.uk.md)**

This document describes how the `ua-administrative-codes` dataset was assembled and processed.

---

## Source Data

### KOATUU Classifier

The primary source is **KOATUU** (Класифікатор об'єктів адміністративно-територіального устрою України — Classifier of Objects of Administrative-Territorial Structure of Ukraine), classifier number **ДК 014-97**.

- **Publisher**: State Statistics Service of Ukraine (Державна служба статистики України)
- **Primary source**: [data.gov.ua](https://data.gov.ua)
- **Format**: official tabular data
- **Coverage**: cumulative codes from 2014 onward (more records than any single official snapshot)

### KATOTTG Classifier

The supplementary source is **KATOTTG** (Класифікатор адміністративно-територіальних одиниць та територій територіальних громад), the current classification system effective since 2020.

- **Publisher**: Ministry of Development of Communities, Territories and Infrastructure of Ukraine
- **Source**: [data.gov.ua](https://data.gov.ua)
- **Snapshot date**: 2026

> **Disclaimer**: This dataset is compiled from publicly available sources. It is NOT an official government registry and is not affiliated with any Ukrainian government agency.

---

## Data Processing Steps

### Step 1: Acquisition

Both KOATUU and KATOTTG data were obtained from data.gov.ua and other publicly available sources. The raw data was available as structured tabular output.

### Step 2: Structural Normalization (KOATUU)

The raw KOATUU data was parsed to extract:

- The 10-digit code for each unit
- The unit name (Ukrainian)
- The hierarchy level derived from the code structure
- Parent-child relationships (derived from code patterns)
- Region (level-1 ancestor) for each unit
- Full address path (constructed by traversing the hierarchy)
- District and council names

The resulting table was written to CSV with UTF-8 encoding and standard comma separation.

### Step 3: Structural Normalization (KATOTTG)

The raw KATOTTG data was parsed to extract the same fields using the UA-prefixed code structure to determine hierarchy. The schema is identical to KOATUU's 11-column structure.

### Step 4: Category Classification

Settlement category codes and names were assigned based on the official category designations in each classifier:

- `С` — село (village)
- `Щ` — селище (settlement)
- `Т` — селище міського типу (urban-type settlement)
- `М` — місто (city/town)
- `Р` — район у місті (city district)

Administrative grouping nodes were left with empty category fields.

---

## Distribution Format

Data is distributed as:

- **Apache Parquet (Snappy)** — recommended for programmatic use, preserves types
- **CSV (UTF-8)** — universal format for broad compatibility

Both formats are published via GitHub Releases. Data files are NOT stored in the Git repository.

---

## Limitations

1. **Cumulative historical data**: The KOATUU dataset contains cumulative codes collected since 2014, including codes that were later cancelled or renamed. This results in more records than any single official snapshot.

2. **Post-2020 raions**: The raion structure in KOATUU does not match the current structure created by the 2020 reform. Use KATOTTG for current administrative boundaries.

3. **Crimea**: Records for Crimean administrative units (codes starting with `01`) reflect the historical KOATUU structure.

---

## Reproducibility

The processing scripts used for normalization are not included in this repository and will not be published. The final output — distributed via GitHub Releases — is the fully processed and validated result. Independent reproduction of identical results from raw sources is not supported.
