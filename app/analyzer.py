from collections import defaultdict


ROOT_CAUSE_RULES = {
    "high_latency": "Possible downstream dependency slowdown or database saturation.",
    "db_connection_errors": "Database connection pool saturation or database endpoint issue.",
    "api_5xx_spike": "Application errors likely caused by failed downstream dependency calls.",
    "queue_depth_increase": "Consumers may be lagging or downstream processing may be slow.",
    "crashloopbackoff": "Recent deployment or missing runtime configuration may be causing pod restarts.",
}


RUNBOOK_MAPPING = {
    "high_latency": "runbooks/high_latency.md",
    "db_connection_errors": "runbooks/database_connection_errors.md",
    "api_5xx_spike": "runbooks/high_latency.md",
    "queue_depth_increase": "runbooks/high_latency.md",
    "crashloopbackoff": "runbooks/crashloopbackoff.md",
}


def group_alerts_by_service(alerts: list[dict]) -> dict:
    grouped = defaultdict(list)

    for alert in alerts:
        grouped[alert["service"]].append(alert)

    return dict(grouped)


def infer_root_cause(alerts: list[dict], logs: list[dict]) -> dict:
    if not alerts:
        return {
            "suspected_root_cause": "No alert data available.",
            "confidence": "low",
            "runbook": None,
        }

    signals = [alert.get("signal", "") for alert in alerts]
    service = alerts[0].get("service", "unknown-service")

    related_logs = [
        log for log in logs
        if log.get("service") == service and log.get("level") in ["ERROR", "WARN"]
    ]

    if "crashloopbackoff" in signals:
        cause = ROOT_CAUSE_RULES["crashloopbackoff"]
        runbook = RUNBOOK_MAPPING["crashloopbackoff"]
        confidence = "high"
    elif "db_connection_errors" in signals:
        cause = ROOT_CAUSE_RULES["db_connection_errors"]
        runbook = RUNBOOK_MAPPING["db_connection_errors"]
        confidence = "high"
    elif "high_latency" in signals and related_logs:
        cause = ROOT_CAUSE_RULES["high_latency"]
        runbook = RUNBOOK_MAPPING["high_latency"]
        confidence = "medium"
    elif "api_5xx_spike" in signals:
        cause = ROOT_CAUSE_RULES["api_5xx_spike"]
        runbook = RUNBOOK_MAPPING["api_5xx_spike"]
        confidence = "medium"
    else:
        primary_signal = signals[0]
        cause = ROOT_CAUSE_RULES.get(primary_signal, "Needs manual investigation.")
        runbook = RUNBOOK_MAPPING.get(primary_signal)
        confidence = "low"

    return {
        "suspected_root_cause": cause,
        "confidence": confidence,
        "runbook": runbook,
        "related_logs": related_logs,
    }


def build_incident_view(alerts: list[dict], logs: list[dict]) -> list[dict]:
    grouped = group_alerts_by_service(alerts)
    incidents = []

    for service, service_alerts in grouped.items():
        analysis = infer_root_cause(service_alerts, logs)

        severities = [alert.get("severity", "warning") for alert in service_alerts]
        severity = "critical" if "critical" in severities else "warning"

        incidents.append(
            {
                "service": service,
                "severity": severity,
                "alert_count": len(service_alerts),
                "signals": ", ".join(
                    sorted(set(alert["signal"] for alert in service_alerts))
                ),
                "team": service_alerts[0].get("team", "unknown-team"),
                "environment": service_alerts[0].get("environment", "unknown"),
                "suspected_root_cause": analysis["suspected_root_cause"],
                "confidence": analysis["confidence"],
                "runbook": analysis["runbook"],
                "related_logs": analysis.get("related_logs", []),
            }
        )

    return incidents