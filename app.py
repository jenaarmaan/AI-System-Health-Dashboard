import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import time
import random

# Page Config
st.set_page_config(
    page_title="AI System Health Sentinel",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Look
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stMetric {
        background-color: #1e2130;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #3d4455;
    }
    .st-emotion-cache-1ky8h60 {
        background-color: #1e2130;
    }
    div[data-testid="stMetricValue"] > div {
        color: #00ffcc;
    }
    .health-badge-up {
        background-color: #00ffcc22;
        color: #00ffcc;
        padding: 5px 10px;
        border-radius: 5px;
        border: 1px solid #00ffcc;
    }
    .health-badge-down {
        background-color: #ff4b4b22;
        color: #ff4b4b;
        padding: 5px 10px;
        border-radius: 5px;
        border: 1px solid #ff4b4b;
    }
    .health-badge-warning {
        background-color: #ffa50022;
        color: #ffa500;
        padding: 5px 10px;
        border-radius: 5px;
        border: 1px solid #ffa500;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HELPER FUNCTIONS ---
def generate_mock_data(n_points=24):
    now = datetime.now()
    times = [now - timedelta(hours=i) for i in range(n_points)][::-1]
    
    data = {
        "timestamp": times,
        "latency": [random.uniform(50, 450) + (100 if i > 18 else 0) for i in range(n_points)],
        "error_rate": [random.uniform(0.1, 2.5) if i < 15 else random.uniform(2, 8) for i in range(n_points)],
        "throughput": [random.randint(1000, 5000) for _ in range(n_points)],
        "drift_score": [random.uniform(0.01, 0.05) if i < 20 else random.uniform(0.1, 0.25) for i in range(n_points)]
    }
    return pd.DataFrame(data)

def get_status_card(model_name, status):
    badge_class = "health-badge-up" if status == "Healthy" else "health-badge-warning" if status == "Degraded" else "health-badge-down"
    st.markdown(f"""
        <div style="background-color: #1e2130; padding: 20px; border-radius: 10px; border-left: 5px solid {'#00ffcc' if status == 'Healthy' else '#ffa500' if status == 'Degraded' else '#ff4b4b'}; margin-bottom: 10px;">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <span style="font-size: 1.1rem; font-weight: bold; color: white;">{model_name}</span>
                <span class="{badge_class}">{status}</span>
            </div>
            <div style="font-size: 0.8rem; color: #a3a8b4; margin-top: 5px;">Last checked: Just now</div>
        </div>
    """, unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.title("🛡️ Sentinel Control")
    selected_model = st.selectbox("Switch Model Environment", ["Production-LLM-V4", "Staging-Chat-V2", "Legacy-Sentiment-V1"])
    refresh_rate = st.slider("Auto-Refresh Interval (sec)", 5, 60, 30)
    
    st.divider()
    st.subheader("Alert Thresholds")
    lat_thresh = st.number_input("Latency (ms) Limit", value=400)
    err_thresh = st.number_input("Error Rate (%) Limit", value=3.0)
    
    if st.button("🚀 Trigger Manual Health Check"):
        with st.spinner("Scanning system endpoints..."):
            time.sleep(1.5)
            st.success("All systems operational.")

# --- MAIN DASHBOARD ---
st.title("AI System Health Dashboard")
st.markdown("Centralized monitoring for model performance, drift, and reliability.")

# Metrics Row
col1, col2, col3, col4 = st.columns(4)
df = generate_mock_data()

with col1:
    st.metric("Avg Latency", f"{int(df['latency'].mean())}ms", f"{int(df['latency'].iloc[-1] - df['latency'].iloc[-2])}ms", delta_color="inverse")
with col2:
    st.metric("Error Rate", f"{round(df['error_rate'].mean(), 2)}%", f"{round(df['error_rate'].iloc[-1] - df['error_rate'].iloc[-2], 2)}%", delta_color="inverse")
with col3:
    st.metric("Drift Score", f"{round(df['drift_score'].iloc[-1], 3)}", f"{round(df['drift_score'].iloc[-1] - df['drift_score'].iloc[-2], 3)}", delta_color="inverse")
with col4:
    st.metric("Throughput", f"{int(df['throughput'].iloc[-1])}/min", f"{int(df['throughput'].iloc[-1] - df['throughput'].iloc[-2])}")

# Status Row
st.subheader("Model Probes Status")
m_col1, m_col2, m_col3 = st.columns(3)
with m_col1: get_status_card("API Gateway", "Healthy")
with m_col2: get_status_card("Model Serving (K8s)", "Healthy")
with m_col3: get_status_card("Data Pipeline", "Degraded")

# Charts Row
st.divider()
c1, c2 = st.columns(2)

with c1:
    st.subheader("Trend Analysis: Error Rate vs Latency")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['timestamp'], y=df['error_rate'], name='Error Rate (%)', line=dict(color='#ff4b4b', width=2)))
    fig.add_trace(go.Scatter(x=df['timestamp'], y=df['latency']/100, name='Latency (ms/100)', line=dict(color='#00ffcc', width=2, dash='dot')))
    fig.update_layout(template="plotly_dark", margin=dict(l=20, r=20, t=20, b=20), height=350, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig, use_container_width=True)

with c2:
    st.subheader("Input Data Drift Distribution")
    # Simulate drift distribution
    drift_data = np.random.normal(0, 1, 1000)
    baseline_data = np.random.normal(0.5, 1.2, 1000)
    fig2 = go.Figure()
    fig2.add_trace(go.Histogram(x=drift_data, name='Baseline', marker_color='#a3a8b4', opacity=0.5))
    fig2.add_trace(go.Histogram(x=baseline_data, name='Live Traffic', marker_color='#00ffcc', opacity=0.75))
    fig2.update_layout(barmode='overlay', template="plotly_dark", margin=dict(l=20, r=20, t=20, b=20), height=350, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig2, use_container_width=True)

# Alerts Panel
st.subheader("Recent Health Alerts")
alerts = [
    {"time": "12:45:02", "type": "WARNING", "msg": "Latency threshold exceeded (482ms) in cluster us-east-1"},
    {"time": "12:15:30", "type": "CRITICAL", "msg": "Database connection timeout detected in inference cache"},
    {"time": "11:20:45", "type": "INFO", "msg": "Auto-scaling event: Spun up 2 new model replicas"},
]

for alert in alerts:
    color = "#ff4b4b" if alert['type'] == "CRITICAL" else "#ffa500" if alert['type'] == "WARNING" else "#00ffcc"
    st.markdown(f"""
        <div style="background-color: #1e2130; padding: 10px 15px; border-radius: 5px; margin-bottom: 8px; font-family: monospace; border-left: 3px solid {color};">
            <span style="color: {color}; font-weight: bold;">[{alert['type']}]</span> 
            <span style="color: #a3a8b4;">{alert['time']}</span> - <span style="color: white;">{alert['msg']}</span>
        </div>
    """, unsafe_allow_html=True)

# Footer
st.divider()
st.caption("AI System Health Sentinel | Day 36 of 50 Day AI Challenge | Built with ❤️ for Production Reliability")
