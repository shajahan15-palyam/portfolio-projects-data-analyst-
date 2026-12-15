# Global Health & Economic Development Analytics

**Business question:** How did life expectancy and economic indicators vary across regions and time?

**Dataset:** Gapminder historical sample, 1952–2007. 1,704 country-year observations; 142 countries. [Source documentation](https://www.gapminder.org/data/).

## Method
Audit missing values and duplicates; apply documented cleaning in the shared runner; execute SQLite queries; export a dashboard and Excel results.

## Findings
In 2007, the unweighted country average life expectancy ranged from about 54.8 years in Africa to 80.7 years in Oceania in this sample.

## Limitations
Historical sample of countries and five-year snapshots; unweighted country means are not population-weighted regional estimates. Association is not causation.

## SQL analysis
- [life expectancy trend](sql/life_expectancy_trend.sql)
- [regional comparison](sql/regional_comparison.sql)
- [country progress](sql/country_progress.sql)
- [income health](sql/income_health.sql)

## Reproduce
From repository root run `python run_analysis.py global-health-economic-trends` after installing requirements. See generated outputs/ for charts, Excel, SQLite, CSVs and data quality audit. Generated files are intentionally not tracked.
