# 14 Self-Hosted Open-Source GitHub Systems for Address Parsing, Phone/Email Validation, CRM Deduplication & PDF/OCR

Verified live via the GitHub API on 2026-12-25. When volume exceeds public API etiquette (>50,000 records/hour) or private customer data must never leave your own server, combine these 14 mature open-source GitHub utility engines offline at $0 per-call cost.

| Open-Source GitHub Utility System | Stars (2026-12-25) | Licence | Language | Normalization Role |
|---|---:|---|---|---|
| [`openvenues/libpostal`](https://github.com/openvenues/libpostal) | 4,939 | MIT | C | International street address parser & normalizer in C (1B+ OSM addresses) |
| [`datamade/usaddress`](https://github.com/datamade/usaddress) | 1,639 | MIT | Python | Probabilistic US street address parser into structured street/unit/ZIP parts |
| [`pelias/pelias`](https://github.com/pelias/pelias) | 3,614 | MIT | Twig | Modular open-source geocoder and reverse geocoder built on OpenStreetMap |
| [`valhalla/valhalla`](https://github.com/valhalla/valhalla) | 6,608 | see-repo-license | C++ | Open-source routing engine with isochrones and truck height/weight limits |
| [`google/libphonenumber`](https://github.com/google/libphonenumber) | 18,429 | Apache-2.0 | C++ | Reference E.164 international phone number parser, formatter & validator |
| [`JoshData/python-email-validator`](https://github.com/JoshData/python-email-validator) | 1,465 | Unlicense | Python | RFC email syntax + DNS MX deliverability validator |
| [`moj-analytical-services/splink`](https://github.com/moj-analytical-services/splink) | 2,649 | MIT | Python | Probabilistic entity deduplication & record linkage at 100M+ rows on DuckDB |
| [`OpenRefine/OpenRefine`](https://github.com/OpenRefine/OpenRefine) | 12,264 | BSD-3-Clause | Java | Interactive messy spreadsheet, address & entity clustering/normalization workbench |
| [`pola-rs/polars`](https://github.com/pola-rs/polars) | 40,905 | MIT | Rust | Blazing-fast multi-threaded Rust DataFrame engine for CSV/Parquet cleaning |
| [`docling-project/docling`](https://github.com/docling-project/docling) | 72,439 | MIT | Python | Open-source PDF/DOCX/table/OCR document parser to clean Markdown and JSON |
| [`datalab-to/marker`](https://github.com/datalab-to/marker) | 41,348 | Apache-2.0 | Python | Fast high-accuracy PDF-to-Markdown converter with table extraction |
| [`Stirling-Tools/Stirling-PDF`](https://github.com/Stirling-Tools/Stirling-PDF) | 99,836 | see-repo-license | TypeScript | Self-hosted all-in-one PDF OCR, merge, split, compress, and redaction API |
| [`gotenberg/gotenberg`](https://github.com/gotenberg/gotenberg) | 13,849 | MIT | Go | Docker-powered stateless API converting HTML/Markdown/Office into crisp PDF quotes |
| [`PaddlePaddle/PaddleOCR`](https://github.com/PaddlePaddle/PaddleOCR) | 94,985 | Apache-2.0 | Python | Multilingual 80+ language OCR toolkit for invoices, receipts & forms |

## Three zero-SaaS production normalization pipelines
1. **Messy CRM & Prospect List Cleaner (Zero Data Leaves Your Server):** Parse raw street strings with `openvenues/libpostal` or `datamade/usaddress`, format phones to E.164 with `google/libphonenumber`, verify syntax/MX with `JoshData/python-email-validator`, and merge duplicate customer records across 1M+ rows on DuckDB with `moj-analytical-services/splink`.
2. **Truck Dispatch & Service-Territory Optimizer:** Geocode job addresses via `pelias/pelias` or US Census Batch, compute 25-minute drive-time service isochrones and low-bridge truck avoidance via `valhalla/valhalla`, and sequence stops via `VROOM-Project/vroom`.
3. **Receipt, Invoice, Permit & Quote Document Factory:** Convert incoming supplier PDFs/scans into structured Markdown/tables via `docling-project/docling`, `datalab-to/marker`, or `PaddlePaddle/PaddleOCR`, clean/redact PDFs with `Stirling-Tools/Stirling-PDF`, and render crisp HTML customer estimates into PDFs via `gotenberg/gotenberg`.

Machine-readable table: [`data/oss_normalization_utility_systems_14.jsonl`](../../data/oss_normalization_utility_systems_14.jsonl).
