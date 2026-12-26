# Models

The fitted K-Means model is reproducible from `outputs/rfm_customer_segments.csv` and `src/clustering.py` using `random_state=42`, `n_init=20`, log1p-transformed RFM features and StandardScaler. Binary model serialization is intentionally not committed; rerun the workflow to recreate it.
