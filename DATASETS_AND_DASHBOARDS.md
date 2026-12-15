# Datasets and interactive dashboards

The publishing workflow regenerates and commits a raw historical CSV dataset and a self-contained interactive HTML dashboard in each project folder. These are regenerated from the same bundled dataset sources, rather than copied byte-for-byte from a previous ZIP. Analysis cleaning rules are documented in each project.

| Project | Source CSV | Interactive dashboard |
|---|---|---|
| [real estate market intelligence](real-estate-market-intelligence/) | [Dataset](real-estate-market-intelligence/dataset.csv) | [Dashboard HTML](real-estate-market-intelligence/dashboard.html) |
| [retail diamond pricing](retail-diamond-pricing/) | [Dataset](retail-diamond-pricing/dataset.csv) | [Dashboard HTML](retail-diamond-pricing/dashboard.html) |
| [restaurant spending analysis](restaurant-spending-analysis/) | [Dataset](restaurant-spending-analysis/dataset.csv) | [Dashboard HTML](restaurant-spending-analysis/dashboard.html) |
| [car sharing utilization](car-sharing-utilization/) | [Dataset](car-sharing-utilization/dataset.csv) | [Dashboard HTML](car-sharing-utilization/dashboard.html) |
| [global health economic trends](global-health-economic-trends/) | [Dataset](global-health-economic-trends/dataset.csv) | [Dashboard HTML](global-health-economic-trends/dashboard.html) |
| [historical stock performance](historical-stock-performance/) | [Dataset](historical-stock-performance/dataset.csv) | [Dashboard HTML](historical-stock-performance/dashboard.html) |

GitHub's file viewer does not run interactive HTML. Download the HTML file using Raw/Download, then open the saved file in Chrome or Edge. Plotly is bundled in each file so no server is required. These are HTML dashboards, not Power BI PBIX files.

If a link is not yet available, check the [publishing workflow](../../actions/workflows/publish-dashboards.yml) and confirm a successful publishing commit. You can also run `python publish_outputs.py` locally after installing requirements.

Data provenance: see source links in each project's README. These are historical teaching datasets, not live corporate data.
