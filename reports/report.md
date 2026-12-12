# Territorial inequality in electricity access

## Abstract
This descriptive analysis examines the geographical concentration of electricity deprivation using published 2024 country estimates and Brazilian 2025 household estimates. The two rankings distinguish severity (share without access) from scale (number without access). Three countries account for about 35% of the global deficit; the 20 largest deficits account for about 78%. The Brazilian national coverage rate masks a significant grid-access challenge in the rural North. These findings support differentiated monitoring but do not establish causal relationships or optimal investment allocations.

## Results
Global electricity access increased from 87% in 2015 to 92% in 2024 (5 percentage points, rounded). Despite that progress, the rural Sub-Saharan African deficit rose from 376 million in 2010 to 447 million in 2024, an increase of 71 million.

The three largest country deficits are Nigeria (87.2 million), Democratic Republic of the Congo (84.7 million) and Ethiopia (57.3 million). The three lowest coverage rates are South Sudan (5.4%), Chad (13.4%) and Malawi (15.6%). Fifteen of the 20 lowest-access countries have coverage below 50%. This distinction changes how public authorities assess need: the absolute ranking emphasizes total people reached, while the relative ranking highlights severity of exclusion. Both are needed, alongside cost, geography, vulnerability and implementation capacity, before budget allocation.

Brazil's household access reached 99.8% in 2025. Regional estimates range from 99.4% (North) to 99.9% (South, Southeast, Central-West). Urban access (99.9%) exceeds rural access (99.3%) by 0.6 percentage points. In the rural North, only 84.9% had access through the general grid, implying 15.1% did not use that source. This is not an estimate of households without any electricity.

## Conclusion
Near-universal average coverage does not imply territorial equality. Monitor both deprivation intensity and population burden, maintain separate indicators of service quality and affordability, and verify locally where grid extension or decentralized solutions are suitable. The evidence is descriptive; a causal evaluation of electrification programmes would require additional data and an identification design.

## Reproducibility
Run `python src/analyze.py` and `python -m unittest discover -s tests -v`. The results are based on rounded published estimates, not microdata. See `docs/methodology.md` for full source links, precision and coverage limitations.
