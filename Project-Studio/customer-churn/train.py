"""Synthetic churn classification; no real customer data."""
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, average_precision_score, roc_auc_score

def main():
    rng = np.random.default_rng(42)
    n = 1000
    tenure = rng.integers(1,73,n)
    spend = rng.uniform(20,100,n)
    tickets = rng.poisson(1.5,n)
    score = -.9 - .035*tenure + .018*spend + .45*tickets
    y = rng.binomial(1,1/(1+np.exp(-score)))
    x = np.column_stack([tenure,spend,tickets])
    xtr,xte,ytr,yte = train_test_split(x,y,test_size=.25,stratify=y,random_state=42)
    for name, model in [("Logistic",LogisticRegression()),("Forest",RandomForestClassifier(n_estimators=100,random_state=42,min_samples_leaf=5))]:
        pipe = make_pipeline(StandardScaler(),model).fit(xtr,ytr)
        p = pipe.predict_proba(xte)[:,1]
        print(name,"ROC-AUC",round(roc_auc_score(yte,p),3),"AP",round(average_precision_score(yte,p),3))
        print(classification_report(yte,p>=.5,zero_division=0))

if __name__ == "__main__":
    main()
