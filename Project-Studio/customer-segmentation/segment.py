"""Synthetic RFM clustering example."""
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

def main():
    rng = np.random.default_rng(42)
    data = pd.DataFrame({
        "recency": np.r_[rng.uniform(1,20,80),rng.uniform(40,100,80),rng.uniform(20,50,80)],
        "frequency": np.r_[rng.integers(15,30,80),rng.integers(1,5,80),rng.integers(5,15,80)],
        "monetary": np.r_[rng.uniform(500,1500,80),rng.uniform(20,200,80),rng.uniform(200,500,80)]})
    scaled = StandardScaler().fit_transform(data)
    candidates = []
    for k in range(2,6):
        labels = KMeans(n_clusters=k,n_init=10,random_state=42).fit_predict(scaled)
        candidates.append((silhouette_score(scaled,labels),k,labels))
    score,k,labels = max(candidates,key=lambda row:row[0])
    data["segment"] = labels
    print("Selected clusters:",k,"Silhouette:",round(score,3))
    print(data.groupby("segment").agg(["mean","count"]).round(2))

if __name__ == "__main__":
    main()
