import os
import csv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(BASE_DIR,'logs')


def write_anomaly_log(line, window_seconds):
    with open(f'{LOG_DIR}/recent_anomalies.log','a') as file:
        file.write(f"========================{len(line)} anomalies detected in {window_seconds} seconds ===============================")
        file.write("\n")
        for timestamp, score, raw_line in line:
            file.write(f"{timestamp}  | {score} | {raw_line}")
            file.write("\n")

