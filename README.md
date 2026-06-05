# AI SRE Incident Copilot

AI SRE Incident Copilot is a DevOps/SRE portfolio project that analyzes sample production alerts, logs, and metrics to generate RCA-style incident summaries and recommended next actions.

I built this project to model the kind of workflow SRE and platform teams deal with during incidents: noisy alerts, related log patterns, service-level symptoms, runbooks, and the need to quickly explain what is happening.

## What it does

- Loads sample alerts, logs, and metrics
- Groups alerts by impacted service
- Connects related warning/error logs
- Infers likely root cause using simple rules
- Maps incidents to runbooks
- Generates RCA-style summaries
- Displays everything in a Streamlit dashboard
- Includes Docker, GitHub Actions, and Kubernetes manifests

## Why this project matters

During production incidents, the hard part is often not just a single alert. The hard part is connecting signals across systems and turning them into a clear action plan.

This project shows how alert context, logs, metrics, and runbooks can be combined into a lightweight incident assistant.

## Tech stack

- Python
- Streamlit
- Pandas
- Docker
- GitHub Actions
- Kubernetes manifests
- JSON logs
- CSV metrics
- Runbook-based recommendations

## Project structure

```text
incident-gpt-ai-sre-copilot/
├── app/
│   ├── dashboard.py
│   ├── analyzer.py
│   ├── rca_generator.py
│   └── data_loader.py
├── data/
│   ├── alerts.json
│   ├── logs.json
│   └── metrics.csv
├── runbooks/
├── docs/
├── k8s/
├── .github/workflows/
├── Dockerfile
├── Makefile
├── requirements.txt
└── README.md