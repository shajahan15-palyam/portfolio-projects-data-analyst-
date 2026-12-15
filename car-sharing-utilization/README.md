# Car-Sharing Fleet Utilization Analytics

**Business question:** Which zones account for the most recorded car-hours, and how are zone peak hours distributed?

**Dataset:** Plotly bundled car-share sample, Montreal. 249 geographic observations. [Source documentation](https://plotly.com/python-api-reference/generated/plotly.express.data.html#plotly.express.data.carshare).

## Method
Audit missing values and duplicates; apply documented cleaning in the shared runner; execute SQLite queries; export a dashboard and Excel results.

## Findings
The bundled dataset contains approximately 272,039.67 total car-hours across 249 locations. Zones whose reported peak hour is 02:00 have the largest combined car-hours in this sample; this is not hourly demand.

## Limitations
No timestamps, trip counts, capacity, pricing or actual hourly demand series. Geographic centroids are not station addresses. Peak hour describes each zone only.

## SQL analysis
- [peak hour groups](sql/peak_hour_groups.sql)
- [top zones](sql/top_zones.sql)
- [zone concentration](sql/zone_concentration.sql)
- [utilization bands](sql/utilization_bands.sql)

## Reproduce
From repository root run `python run_analysis.py car-sharing-utilization` after installing requirements. See generated outputs/ for charts, Excel, SQLite, CSVs and data quality audit. Generated files are intentionally not tracked.
