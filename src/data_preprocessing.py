import pandas as pd
def load_transactions(path):
    df=pd.read_excel(path); df.columns=["InvoiceNo","StockCode","Description","Quantity","InvoiceDate","UnitPrice","CustomerID","Country"]
    df["InvoiceDate"]=pd.to_datetime(df["InvoiceDate"],errors="coerce"); df["Quantity"]=pd.to_numeric(df["Quantity"],errors="coerce"); df["UnitPrice"]=pd.to_numeric(df["UnitPrice"],errors="coerce"); df["IsCancellation"]=df["InvoiceNo"].astype("string").str.startswith("C",na=False); df["Revenue"]=df["Quantity"]*df["UnitPrice"]; return df
def positive_customer_sales(df):
    x=df.drop_duplicates().dropna(subset=["CustomerID","InvoiceDate","Quantity","UnitPrice"]).copy(); x=x[(~x["IsCancellation"])&(x["Quantity"]>0)&(x["UnitPrice"]>0)]; x["CustomerID"]=x["CustomerID"].astype(int); x["Revenue"]=x["Quantity"]*x["UnitPrice"]; return x
