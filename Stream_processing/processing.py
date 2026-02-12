import pandas as pd
import joblib
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_DIR = os.path.join(BASE_DIR,'artifacts')

component_freq_map =joblib.load(os.path.join(FILE_DIR,'component_freq.pkl'));
event_freq_map = joblib.load(os.path.join(FILE_DIR,'event_freq.pkl'));

def process_log_line(line):
    parts = line.split("|")

    if(len(parts) < 4):
        return None
    
    timestamp = pd.to_datetime(parts[0], format ='%Y%m%d-%H:%M:%S:%f', errors='coerce')
    component = parts[1]
    event = parts[3]

    params = []
    if (len(parts) > 4):
        params = parts[4:]

    num_of_params = len(params)
    hour = timestamp.hour
    minute = timestamp.minute
    second = timestamp.second

    message_len = len(event)

    component_freq = component_freq_map.get(component, 1e-6)
    event_freq = event_freq_map.get(event, 1e-6)

    feature_vector = [num_of_params,event_freq,component_freq,hour,minute,second,message_len]
    return timestamp,feature_vector



