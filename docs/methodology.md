# Methods and provenance

Access date: 2026-12-12. The country snapshots are manual transcriptions of published rounded point estimates, not raw API responses. Figure values were checked visually. All analysis uses the values as published, preserving precision.

| File | Source | Reference year / units |
|---|---|---|
| low_access_2024.csv | IEA, IRENA, UNSD, World Bank, WHO (2026), *Tracking SDG 7: The Energy Progress Report*, figure 1.12, printed p. 21 | 2024 population %, millions of people, 2010–24 annualized gain in percentage points |
| high_deficit_2024.csv | Same report, figure 1.11, printed p. 20 | 2024 millions of people |
| brazil_2025.csv | IBGE PNAD Contínua, Características gerais dos domicílios e moradores, via Agência Gov, 17 Apr 2026 | 2025 percentage of households |
| global_context.csv | UN SDG report 2026, Goal 7; joint press release 24 Jun 2026 | global percentages and million people |

Sources:
- https://trackingsdg7.esmap.org/downloads
- https://www.iea.org/files/5e20ffbb-fdb0-4bc4-98ea-41add3575f2f/TrackingSDG7TheEnergyProgressReport%2C2026.pdf
- Visual verification copy: https://africanschoolregulation.org/wp-content/uploads/2026/11/IRENA_POL_Tracking_SDG7_energy_progress_2026_.pdf (PDF pages 30 and 31, one-based)
- https://unstats.un.org/sdgs/report/2026/Goal-07
- https://www.worldbank.org/en/news/press-release/2026/06/16/accelerating-universal-energy-access
- https://agenciagov.ebc.com.br/noticias/202604/ibge-99-8-dos-domicilios-brasileiros-tem-acesso-a-energia-eletrica
- https://sidra.ibge.gov.br/tabela/6737
- World Bank indicator: https://data.worldbank.org/indicator/EG.ELC.ACCS.ZS

## Calculations
Relative deficit = 100 − access percentage. Absolute deficit is the published number of people lacking electricity; if computing from a population estimate, use population × relative deficit / 100 with same year and source compatibility. Rank ascending access or descending absolute deficit. Concentration = sum of selected deficits / official global deficit × 100. Gaps = differences in percentage points. No imputation or causal modeling. Do not sum overlapping geographic aggregates or merge person-level percentages with household percentages. Country selections contain overlapping observations; check equality but never add both lists together.

## Limitations and future work
Rounded estimates produce approximate differences; no standard errors are available in this snapshot. Rankings can be sensitive to revisions. The 20-country subsets are selected by the source and cannot represent an unbiased sample for socioeconomic correlations. The world trend uses rounded UN values for 2015 and 2024; no complete yearly series is supplied. Municipal and state rankings, socioeconomic models and measures of reliability are outside this release. Grid access and any-source access are distinct; alternative electrical sources count as electricity access. PNAD is a survey, not a census. Use official survey estimates and precision measures before making small-area comparisons.

Direct API request from execution environment failed due to DNS/network restrictions. Public documents were accessible through web research. The script is offline and verifies the transformations, not the underlying institutions' survey estimates.

## Rights
The report is published under CC BY-NC 3.0 IGO; the extracts here contain selected factual numerical values and original calculations, not copied graphics or text. Source attribution is mandatory; verify applicable dataset and reuse terms before commercial redistribution. This analysis is independent and not endorsed by the source agencies. No MIT license is asserted over source data.
