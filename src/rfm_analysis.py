import pandas as pd
def build_rfm(sales):
    ref=sales["InvoiceDate"].max()+pd.Timedelta(days=1)
    return sales.groupby("CustomerID",as_index=False).agg(Recency=("InvoiceDate",lambda x:(ref-x.max()).days),Frequency=("InvoiceNo","nunique"),Monetary=("Revenue","sum")), ref
