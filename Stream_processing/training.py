import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import joblib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_DIR = os.path.join(BASE_DIR,'artifacts')
LOG_DIR = os.path.join(BASE_DIR,'logs')


rows = []
with open(f"{LOG_DIR}/HealthApp.log") as file:
    for f in file:
        parts = f.split('|')
        base = {
            'timestamp': parts[0],
            'component':parts[1],
            'constant':parts[2],
            'event':parts[3]
        }

        params = parts[4:]

        for i,val in enumerate(params):
            base[f"params_{i+1}"] = val
        
        rows.append(base)

df = pd.DataFrame(rows)        

df['timestamp'] = pd.to_datetime(df['timestamp'], format='%Y%m%d-%H:%M:%S:%f', errors='coerce')
df['constant'] = df['constant'].astype('int')

df['hour'] = df['timestamp'].dt.hour
df['minute'] = df['timestamp'].dt.minute
df['second'] = df['timestamp'].dt.second
df['message_len'] = df['event'].str.len()

component_freq = df['component'].value_counts(normalize=True)
df['component_freq'] = df['component'].map(component_freq)

event_freq = df['event'].value_counts(normalize=True)
df['event_freq'] = df['event'].map(event_freq)


param_cols = [col for col in df.columns if col.startswith('params_')]
df['num_of_params'] = df[param_cols].notna().sum(axis = 1)

feature_cols = ['num_of_params','event_freq', 'component_freq','hour','minute','second','message_len']
X = df[feature_cols]
X = X.fillna(1e-6)

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

forest = IsolationForest(n_estimators=200, contamination=0.03, random_state=42)
forest.fit(X_scaled)

df['anomaly_score'] = -forest.decision_function(X_scaled)
df['prediction'] = forest.predict(X_scaled)
df['prediction'] = df['prediction'].map({-1:1,1:0})
threshold = df['anomaly_score'].quantile(0.99)

joblib.dump(forest, os.path.join(FILE_DIR,'model.pkl'))
joblib.dump(scaler, os.path.join(FILE_DIR,'scaler.pkl'))
joblib.dump(component_freq,os.path.join(FILE_DIR,'component_freq.pkl'))
joblib.dump(event_freq,os.path.join(FILE_DIR,'event_freq.pkl'))
joblib.dump(threshold, os.path.join(FILE_DIR,'threshold.pkl'))

