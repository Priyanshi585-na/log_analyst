import pandas as pd
import joblib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_DIR = os.path.join(BASE_DIR,'artifacts')
  
forest = joblib.load(os.path.join(FILE_DIR,'model.pkl'));
scaler = joblib.load(os.path.join(FILE_DIR,'scaler.pkl'));

feature_order = ['num_of_params','event_freq', 'component_freq','hour','minute','second','message_len']

def score_event(feature):
    X = pd.DataFrame([feature], columns = feature_order)
    X_Scaled = scaler.transform(X)
    score = -forest.decision_function(X_Scaled)[0]

    return score