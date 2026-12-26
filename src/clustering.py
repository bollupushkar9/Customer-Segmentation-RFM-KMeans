import numpy as np, pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score,davies_bouldin_score
def evaluate_k(rfm,k_values=range(2,8),random_state=42):
    X=StandardScaler().fit_transform(np.log1p(rfm[["Recency","Frequency","Monetary"]])); rows=[]
    for k in k_values:
        m=KMeans(n_clusters=k,n_init=20,random_state=random_state); labels=m.fit_predict(X); rows.append({"k":k,"inertia":m.inertia_,"silhouette":silhouette_score(X,labels),"davies_bouldin":davies_bouldin_score(X,labels)})
    return pd.DataFrame(rows),X
