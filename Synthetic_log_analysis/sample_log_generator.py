import random
from datetime import datetime, timedelta
import pandas as pd

# log_sample = ["timestamp","service","level","message","latency","anamoly"]

total_logs = 5000
anomaly_logs = 150

SERVICES = ["AuthService","PaymentService","SearchService","OrderService"]
LOG_LEVELS = ["ERROR","INFO","WARN"]

MESSAGES ={
    "AuthService":["Login success user = {}","Tokn validated for user = {}"],
    "PaymentService":["Payment successful for order = {}","Payment authorized order = {}"],
    "SearchService":["Search completed successfully","Query serves in {}ms"],
    "OrderService":["Order created order= {}","Order shipped order = {}"]
}

ANOMALY_MESSAGES = ["Timeout after {}ms","Database connnection failed","Unexpected ull poiter exception","Serialization failure in module XJ-42"]

START_TIME = datetime.now() - timedelta(days=1)

def random_timestamp():
    delta_seconds = random.randint(0,24*60*60)
    return START_TIME+timedelta(seconds=delta_seconds)

def generate_normal_log():
    service = random.choice(SERVICES)
    message = random.choice(MESSAGES[service])
    latency = random.randint(50,300)

    return {
        "timestamp":random_timestamp(),
        "service":service,
        "level":"INFO",
        "message":message,
        "latency":latency,
        "is_anomaly":0
    }

def generate_anomaly_log():
    service = random.choice(SERVICES)
    level = random.choice(["WARN","ERROR"])
    message = random.choice(ANOMALY_MESSAGES)
    latency = random.randint(3000,12000)

    return {
        "timestamp":random_timestamp(),
        "service":service,
        "level":level,
        "message":message,
        "latency":latency,
        "is_anomaly":1
    }



logs = []

for _ in range(total_logs - anomaly_logs):
    logs.append(generate_normal_log())

for _ in range(anomaly_logs):
    logs.append(generate_anomaly_log())

random.shuffle(logs)

df = pd.DataFrame(logs)
df.to_csv("synthetic_logs.csv", index = False)

print(df.head())