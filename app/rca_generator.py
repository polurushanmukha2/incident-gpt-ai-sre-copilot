def generate_rca_summary(incident: dict) -> str:
    service = incident["service"]
    severity = incident["severity"]
    signals = incident["signals"]
    team = incident["team"]
    environment = incident["environment"]
    root_cause = incident["suspected_root_cause"]
    confidence = incident["confidence"]
    runbook = incident.get("runbook") or "No mapped runbook found."

    return f"""
### RCA Summary

**Impacted service:** {service}  
**Environment:** {environment}  
**Severity:** {severity}  
**Owning team:** {team}  

**Observed symptoms:**  
The service triggered alerts related to: {signals}.

**Suspected root cause:**  
{root_cause}

**Confidence:**  
{confidence}

**Recommended next actions:**  
1. Review recent deployments and configuration changes for the impacted service.
2. Check related logs and traces around the alert timestamp.
3. Validate downstream dependencies such as database, queue, or external API calls.
4. Follow the mapped runbook: `{runbook}`.
5. After mitigation, add a prevention item to reduce repeat incidents.

**Prevention idea:**  
Add stronger pre-deployment validation, improve alert context, and document the final fix in the runbook.
"""