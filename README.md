# Identifying London Areas for Health Intervention

An exploratory data analysis project (Data Analysis Assessment 1) identifying the London borough and local areas most in need of health intervention, using the English Indices of Deprivation 2025.

Summary below - for visualisations and full details consult London Health Deprivation Areas report - html version for quick access. For full functionality, open the py file with marimo by forking the repo and running " marimo run London-health-deprivation-areas-report.py "in the terminal. 

## Objective

A London-based health charity wants to know where its resources would have the most impact. This analysis identifies the most health-deprived London borough, then drills down to specific LSOAs within it to recommend targeting.

## Data Sources

English Indices of Deprivation 2025 (UK Government) — deprivation.communities.gov.uk
Subset containing Index of Multiple Deprivation (IMD) and Health Deprivation and Disability Rank (HDDR) for English local authorities and LSOAs.
LSOA 2021 boundaries — Greater London Authority Statistical GIS Boundary Files, via the London Data Store
LSOA definitions — ONS Census 2021 geographies

## Method

- Loaded all 296 English local authorities; no null values found.
- Filtered to London boroughs (LA codes starting E09) — 33 entries, including the City of London.
- Sorted by HDDR first, IMD second, keeping IMD as a context/validation variable alongside the health-specific measure.
- Downloaded LSOA-level data for Hackney (149 LSOAs) and identified the most health-deprived areas.
- Mapped targeted LSOAs using GeoPandas and the Hackney shapefile (data/Hackney-LSOA-shape/).

## Key Results

- Hackney is the most health-deprived London borough, with an HDDR of 32 out of 295 English local authorities — roughly half the next boroughs, Islington (64) and Tower Hamlets (65). Hackney's IMD rank of 10 supports this.
- Health deprivation varies widely within Hackney: the lowest LSOAs rank below ~1,880 for HDDR while the median sits at ~8,300, with the most affluent reaching ~30,000.
- Recommended target LSOAs: Hackney 023C, 017D and 019A (all IMD decile 1). 017D is highlighted as the first choice — its IMD rank of 2,609 is nearly twice as deprived as 023C's 5,767, despite a slightly higher HDDR. Hackney 004C (IMD 890) is a further candidate.

## Limitations & Next Steps

- Health deprivation is measured in general terms, not by specific health challenge — further analysis into Hackney's particular health needs would add depth.
- Local context (existing services, access barriers such as language) would be essential before acting on the recommendations.
- Possible extensions: deeper analysis of the IMD components, London-wide LSOA comparison, and a full Hackney LSOA health deprivation map.
