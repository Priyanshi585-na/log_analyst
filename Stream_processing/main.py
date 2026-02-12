from collections import deque
from processing import process_log_line
from score_event import score_event
from datetime import timedelta
from write_anomaly import write_anomaly_log
import joblib
import csv
import os



BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_DIR = os.path.join(BASE_DIR,'artifacts')
LOG_DIR = os.path.join(BASE_DIR,'logs')

window_seconds = 30
threshold = joblib.load(os.path.join(FILE_DIR,'threshold.pkl'));
recent_anomalies = deque()

score_path = os.path.join(LOG_DIR, 'score.csv')

with open(score_path, 'a', newline='') as score_file:

    writer = csv.writer(score_file)

    with open(os.path.join(LOG_DIR, "HealthApp.log")) as log_file:
        for line in log_file:

            result = process_log_line(line)

            if result is None:
                continue

            timestamp, features = result
            score = score_event(features)

            writer.writerow([timestamp, score])

            if score > threshold:
                recent_anomalies.append((timestamp, score, line.strip()))

            while (recent_anomalies and timestamp - recent_anomalies[0][0] > timedelta(seconds=window_seconds)):
                recent_anomalies.popleft()

            if len(recent_anomalies) >= 3:
                write_anomaly_log(list(recent_anomalies), window_seconds)
                recent_anomalies.clear()
