# Customer Segmentation and Retail Sales Insights Using RFM Analysis and K-Means Clustering

An end-to-end machine-learning portfolio project that turns retail transactions into customer-level RFM features, evaluates K-Means solutions, and translates verified segment profiles into testable business actions.

## Business problem
A retailer needs to distinguish recent, frequent, valuable and inactive customers instead of applying one marketing treatment to everyone.

## Verified results
- Customers analysed: **4,338**
- Positive recorded revenue: **£8,887,208.89**
- Analysis period: **2010-12-01 to 2011-12-09**
- Selected clusters: **k=2**
- Silhouette score: **0.433**
- Davies-Bouldin index: **0.892**

## Methodology
1. Download the official UCI Online Retail workbook.
2. Inspect types, missing values, duplicates, cancellations and non-positive values.
3. Preserve the source and create a positive completed-purchase customer view.
4. Engineer Recency, Frequency (distinct completed invoices) and Monetary (positive revenue).
5. Apply `log1p`, then `StandardScaler`; compare k=2 through k=7 using silhouette, Davies-Bouldin and inertia.
6. Select k using metrics, profile separation, cluster sizes and business interpretability.
7. Produce privacy-safe outputs, visualizations, reports and a Streamlit dashboard.

## RFM definitions
- **Recency:** days since the latest customer purchase, using latest transaction date plus one day as the reference.
- **Frequency:** distinct completed invoice count.
- **Monetary:** total positive purchase revenue.
CustomerID is never used as a clustering feature.

## Visual previews
![Monthly revenue](visualizations/monthly_revenue.png)
![Segment distribution](visualizations/cluster_distribution_pie.png)
![RFM clusters](visualizations/recency_vs_monetary.png)
![Model evaluation](visualizations/silhouette_scores.png)

## Run locally
```bash
pip install -r requirements.txt
# download Online Retail.xlsx into data/
streamlit run dashboard/app.py
```
Execute notebooks from the repository root with Jupyter.

## Structure
`src/` reusable preprocessing, RFM, clustering and visualization modules; `notebooks/` six workflow notebooks; `visualizations/` EDA and model charts; `outputs/` generated tables and metrics; `reports/` executive summary, insights and recommendations; `dashboard/` Streamlit application; `models/` model-artifact documentation.

## Limitations
This is historical observational data. Revenue is not profit, and clustering does not prove customer intent or campaign causality. Missing CustomerID rows cannot be assigned to RFM segments. Returns and cancellations are retained for quality reporting but excluded from positive-purchase modelling. Recommendations require experimentation and business validation.

## Author
**Pushkar** — Data Science & Data Analytics portfolio project.
