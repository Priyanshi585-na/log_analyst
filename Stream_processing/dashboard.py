import streamlit as st
from streamlit_autorefresh import st_autorefresh
import matplotlib.pyplot as plt
import pandas as pd
import os
import joblib

st.set_page_config(
    page_title="Anomaly Detector",
    layout="wide",
    initial_sidebar_state="collapsed"
)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(BASE_DIR, 'logs')
FILE_DIR = os.path.join(BASE_DIR, 'artifacts')
threshold = joblib.load(os.path.join(FILE_DIR, 'threshold.pkl'))

st.title("Anomaly Detector")
st.subheader("Recent Anomalies Analysis")
st_autorefresh(interval = 5000)
st.sidebar.write(f"Auto-refresh interval: 5 seconds")


try:
    df = pd.read_csv(os.path.join(LOG_DIR, 'score.csv'), names=['timestamp', 'score'])
    df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
    df = df.sort_values("timestamp")
    recent_df = df.tail(500)
    anomaly_count = (recent_df['score'] > threshold).sum()
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Anomalies (last 500)", anomaly_count)
    col2.metric("Total events", len(df))
    col3.metric("Current score", round(recent_df['score'].iloc[-1], 4))
    
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(6,3))
    fig.patch.set_facecolor('#0e1117')
    ax.set_facecolor('#1a1a2e')
    
    ax.plot(recent_df['timestamp'], recent_df['score'], 
            label="Score", color="#00d9ff", linewidth=1, alpha=0.8)
    

    ax.axhline(y=threshold, label="Threshold", 
               color="#ff4444", linestyle="--", linewidth=1)

    anomalies = recent_df[recent_df['score'] > threshold]
    ax.scatter(anomalies['timestamp'], anomalies['score'], 
               color='#ff4444', s=50, zorder=5, alpha=0.8, edgecolors='white', linewidth=0.5)
    
    ax.set_xlabel('Timestamp', color='#e0e0e0')
    ax.set_ylabel('Anomaly Score', color='#e0e0e0')
    ax.set_ylim(bottom = threshold- 0.2)
    ax.tick_params(colors='#b0b0b0', labelsize=10)
    ax.grid(True, alpha=0.2, color='#00cccc')
    ax.legend(loc='upper left', framealpha=0.9, facecolor='#1a1a2e', edgecolor='#404040', fontsize=10)
    
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    st.pyplot(fig)
    
except Exception as e:
    print(e)
    st.text("No alerts yet!")

st.success("Monitoring")