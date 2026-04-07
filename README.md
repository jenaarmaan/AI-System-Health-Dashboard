# 🛡️ AI System Health Sentinel (Day 36/50)

Building a centralized health monitoring dashboard for production AI systems to track drift, reliability, and costs.

## 🔴 Pain Point
AI systems run in production without centralized health monitoring. Organizations lack a unified view of model performance, drift, cost, and reliability.

## 🎯 2-Hour Outcome
- **Model Status Monitor**: Visual system probes for API Gateways, K8s Serving, and Pipelines.
- **Error Rate Tracking**: Real-time time-series visualization for error spikes and latency.
- **Performance Metrics Panel**: Drift scores, latency benchmarks, and throughput monitoring.
- **Alert System**: Console for critical, warning, and info-level automated alerts.

## 🚀 Tech Stack
- **Dashboard**: [Streamlit](https://streamlit.io/)
- **Visuals**: [Plotly](https://plotly.com/)
- **Data Engine**: Pandas & NumPy for mock metric simulation.

## 💻 How to Run Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the dashboard:
   ```bash
   streamlit run app.py
   ```

## 📊 Deployment
Deployed to **Hugging Face Spaces** for real-time visualization and public accessibility.
