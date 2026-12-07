"""Synthetic taxi-fare regression example; not trained on real Uber data."""
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def haversine(lat1, lon1, lat2, lon2):
    a, b, c, d = map(np.radians, (lat1, lon1, lat2, lon2))
    q = np.sin((c-a)/2)**2 + np.cos(a)*np.cos(c)*np.sin((d-b)/2)**2
    return 6371 * 2 * np.arcsin(np.sqrt(np.clip(q, 0, 1)))

def main():
    rng = np.random.default_rng(42)
    n = 800
    lat = rng.uniform(18.45, 18.60, n)
    lon = rng.uniform(73.75, 74.0, n)
    km = haversine(lat, lon, lat+rng.normal(0,.025,n), lon+rng.normal(0,.025,n))
    hour = rng.integers(0,24,n)
    passengers = rng.integers(1,5,n)
    fare = np.maximum(20, 40 + 15*km + 20*((hour>=17)&(hour<=20)) + rng.normal(0,15,n))
    x = np.column_stack([km,hour,passengers])
    xtr,xte,ytr,yte = train_test_split(x,fare,test_size=.25,random_state=42)
    for name, model in [("Median", DummyRegressor(strategy="median")), ("Linear",LinearRegression()),("Ridge",Ridge()),("Lasso",Lasso(alpha=.1))]:
        pipe = make_pipeline(StandardScaler(),model).fit(xtr,ytr)
        pred = pipe.predict(xte)
        print(name, {"MAE":round(mean_absolute_error(yte,pred),2),"RMSE":round(mean_squared_error(yte,pred)**.5,2),"R2":round(r2_score(yte,pred),3)})

if __name__ == "__main__":
    main()
