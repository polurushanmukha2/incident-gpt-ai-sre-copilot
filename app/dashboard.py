import pandas as pd
import streamlit as st

from analyzer import build_incident_view
from data_loader import load_alerts, load_logs, load_metrics
from rca_generator import generate_rca_summary


st.set_page_config(
    page_title="AI SRE Incident Copilot",
    page_icon="🛠️",
    layout="wide",
)

st.title("AI SRE Incident Copilot")
st.caption(
    "A DevOps/SRE portfolio project that groups alerts, connects logs and metrics, "
    "and generates RCA-style incident summaries."
)

alerts = load_alerts()
logs = load_logs()
metrics = load_metrics()
incidents = build_incident_view(alerts, logs)

st.subheader("Active Incidents")

incident_df = pd.DataFrame(
    [
        {
            "service": incident["service"],
            "severity": incident["severity"],
            "signals": incident["signals"],
            "team": incident["team"],
            "confidence": incident["confidence"],
        }
        for incident in incidents
    ]
)

st.dataframe(incident_df, use_container_width=True)

selected_service = st.selectbox(
    "Select a service to investigate",
    [incident["service"] for incident in incidents],
)

selected_incident = next(
    incident for incident in incidents
    if incident["service"] == selected_service
)

left, right = st.columns(2)

with left:
    st.subheader("Incident Details")
    st.write(f"**Service:** {selected_incident['service']}")
    st.write(f"**Severity:** {selected_incident['severity']}")
    st.write(f"**Signals:** {selected_incident['signals']}")
    st.write(f"**Owning Team:** {selected_incident['team']}")
    st.write(f"**Suspected Root Cause:** {selected_incident['suspected_root_cause']}")
    st.write(f"**Confidence:** {selected_incident['confidence']}")
    st.write(f"**Mapped Runbook:** {selected_incident['runbook']}")

with right:
    st.subheader("Related Logs")
    related_logs = selected_incident.get("related_logs", [])
    if related_logs:
        st.dataframe(pd.DataFrame(related_logs), use_container_width=True)
    else:
        st.info("No related warning/error logs found for this service.")

st.subheader("Metrics")
service_metrics = metrics[metrics["service"] == selected_service]
st.line_chart(
    service_metrics.set_index("timestamp")[["p95_latency_ms", "error_rate_percent"]]
)

st.subheader("Generated RCA")
st.markdown(generate_rca_summary(selected_incident))