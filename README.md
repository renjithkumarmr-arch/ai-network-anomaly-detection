# AI-Based Network Anomaly Detection System

This project demonstrates how Machine Learning can be used to proactively detect network anomalies in enterprise and SD-WAN environments.

## Problem Statement
Traditional network monitoring relies on static thresholds. This system uses AI to learn normal behavior and automatically flag abnormal patterns.

## Features
- Unsupervised anomaly detection using Isolation Forest
- Detects latency, jitter, packet loss, and throughput issues
- Interactive Streamlit dashboard
- Realistic network data simulation

## Technology Stack
- Python
- pandas, numpy
- scikit-learn
- Streamlit
- matplotlib

## How to Run
```bash
pip install -r requirements.txt
python src/generate_data.py
python src/train_model.py
streamlit run app.py
