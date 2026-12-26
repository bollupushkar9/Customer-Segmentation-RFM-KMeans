import json
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
ROOT=Path(__file__).resolve().parents[1]; out=ROOT/"outputs"
st.set_page_config(page_title="Customer Segmentation | RFM",layout="wide")
metrics=json.loads((out/"metrics.json").read_text()); rfm=pd.read_csv(out/"rfm_customer_segments.csv"); profiles=pd.read_csv(out/"segment_profiles.csv"); scores=pd.read_csv(out/"cluster_evaluation.csv")
st.title("Customer Segmentation and Retail Sales Insights")
st.caption("Anonymised RFM/K-Means portfolio dashboard. Customer IDs are never displayed.")
cols=st.columns(5)
for c,label,value in zip(cols,["Customers","Positive revenue","Average recency","Average frequency","Average monetary"],[f"{metrics['unique_customers']:,}",f"£{metrics['positive_revenue']:,.0f}",f"{rfm.Recency.mean():.1f} days",f"{rfm.Frequency.mean():.1f}",f"£{rfm.Monetary.mean():,.0f}"]): c.metric(label,value)
choice=st.sidebar.multiselect("Segments",sorted(rfm.Segment.unique()),default=sorted(rfm.Segment.unique())); view=rfm[rfm.Segment.isin(choice)]
st.subheader("Segment distribution"); st.plotly_chart(px.bar(profiles[profiles.Segment.isin(choice)],x="Segment",y="Customers",color="Segment"),use_container_width=True)
st.subheader("Segment profiles"); st.dataframe(profiles[profiles.Segment.isin(choice)].drop(columns=["Cluster"]),use_container_width=True)
a,b=st.columns(2); a.plotly_chart(px.scatter(view,x="Recency",y="Monetary",color="Segment",hover_data=[]),use_container_width=True); b.plotly_chart(px.scatter(view,x="Frequency",y="Monetary",color="Segment",hover_data=[]),use_container_width=True)
st.subheader("Model evaluation"); st.dataframe(scores,use_container_width=True)
st.info("Recommendations are proposed actions, not guaranteed outcomes. Monitor response, conversion, retention, margin and unsubscribe KPIs through controlled tests.")
