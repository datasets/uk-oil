UK oil production rose from almost nothing in 1970 to a peak of 137 million tonnes in 1999, as the North Sea fields came on stream, and was 31 million tonnes in 2025, less than a quarter of the peak. For 25 years, from 1981 to 2005, the UK exported more oil than it imported; it has been a net importer ever since. This dataset gives the UK's production, imports, exports, refining and use of crude oil and petroleum products each year since 1970, from the government's Digest of UK Energy Statistics.

## What stands out

- **The UK now imports about 32 million tonnes more oil than it exports** (2025), against a net export surplus of 55 million tonnes in 1999.
- **Demand has fallen by two-fifths since the 1970s**: inland deliveries of petroleum products were 58 million tonnes in 2025, against 100 million in 1973.
- **UK refineries process less than half what they did**: 49 million tonnes of crude and feedstocks in 2025, against 114 million in 1973.

## Data

- `data/uk-oil.csv`: one row per year, 1970 to 2025, in thousand tonnes: crude oil imports and exports, indigenous production (total, onshore and feedstocks), refinery throughput and output, petroleum product imports and exports, inland deliveries, and net exports of crude, products and both together (negative values mean net imports).

Crude oil here includes natural gas liquids and refinery feedstocks, as in DUKES. Inland deliveries measure UK demand for petroleum products, excluding fuel used by refineries themselves. DUKES revises recent years with each edition. In two years the published crude oil net exports differ from exports minus imports (by 10,000 thousand tonnes in 1976 and 270 in 1984); the figures are as published.

## Source and licence

Department for Energy Security and Net Zero, [Digest of UK Energy Statistics (DUKES), chapter 3](https://www.gov.uk/government/statistics/petroleum-chapter-3-digest-of-united-kingdom-energy-statistics-dukes), table 3.1.1: crude oil and petroleum products, production, imports and exports, 1970 to 2025 (published 30 July 2026). Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

## Upkeep

Updated annually. DESNZ publishes a new edition of DUKES each July; a GitHub Actions job checks monthly, finds the current table through the GOV.UK content API, rebuilds the file with `python3 scripts/build.py` (it needs openpyxl), runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. The figures quoted above are for 2025.
