import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv("synthetic_logs.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"])
df["hour"] = df["timestamp"].dt.hour
df["message_length"] = df["message"].str.len()

log_level_map = {"INFO":0,"WARN":1,"ERROR":2}

df["log_level_encoded"] = df["level"].map(log_level_map)
df["service_encoded"] = df["service"].astype("category").cat.codes

feature_cols = [
    "message_length","log_level_encoded","service_encoded","hour","latency"
]

X = df[feature_cols]


isofor = IsolationForest(n_estimators=200,contamination=0.03,random_state=42)

isofor.fit(X)

df["anomaly_score"] = -isofor.decision_function(X)
df["prediction"] = isofor.predict(X)
df["prediction"] =  df["prediction"].map({1:0,-1:1})


# print(pd.crosstab(df["is_anomaly"],df["prediction"]))

print(df.sort_values("anomaly_score",ascending=False).head(10)[ ["timestamp", "service", "level", "message", "latency", "anomaly_score"]])