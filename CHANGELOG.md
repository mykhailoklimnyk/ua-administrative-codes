# Changelog

> **[Читати українською](CHANGELOG.uk.md)**

All notable changes to this dataset are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning follows [Semantic Versioning](https://semver.org/) adapted for datasets:

- **MAJOR**: breaking schema changes (column removals, renames, type changes)
- **MINOR**: new columns or significant data additions
- **PATCH**: data corrections, documentation fixes

---

## [Unreleased]

---

## [0.1.0] — 2026-03-04

### Added

- Initial pre-release of KOATUU dataset with ~48,700 administrative-territorial units
- KATOTTG dataset with ~31,993 administrative-territorial units (current system since 2020)
- Hierarchical structure: oblast (27), raion/city (~740), council/group (~12,900), settlement (~35,000)
- Settlement category codes and names (С, Щ, Т, М, Р)
- Parent-child relationships via `parent_code` column
- Full hierarchical address path in `full_address` column
- Apache Parquet (Snappy) and CSV distribution via GitHub Releases
- Frictionless Data Package descriptor (`datapackage.json`)
- JSON Schema Draft-07 (`schema/schema.json`)
- Bilingual schema documentation (EN: `schema/schema.md`, UK: `schema/schema.uk.md`)
- Bilingual data quality report (EN: `docs/DATA_QUALITY_REPORT.md`, UK: `docs/DATA_QUALITY_REPORT.uk.md`)
- Bilingual methodology documentation (EN: `docs/METHODOLOGY.md`, UK: `docs/METHODOLOGY.uk.md`)
- CITATION.cff for machine-readable citation
- Zenodo deposit metadata (`.zenodo.json`)
- CodeMeta descriptor (`codemeta.json`)

---

[Unreleased]: https://github.com/mykhailoklimnyk/ua-administrative-codes/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/mykhailoklimnyk/ua-administrative-codes/releases/tag/v0.1.0
