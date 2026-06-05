# High Latency Runbook

## When to use this

Use this runbook when a service shows elevated p95 or p99 latency, slow API responses, timeout errors, or downstream dependency delays.

## Common symptoms

- p95 or p99 latency crosses the service threshold
- Requests start timing out
- Error rate increases slowly after latency rises
- Downstream services or databases respond slowly
- Users report slow page loads or delayed transactions

## First checks

1. Check recent deployments for the impacted service.
2. Review CPU, memory, and pod restart metrics.
3. Check dependency latency for database, queue, cache, and external APIs.
4. Review logs and traces around the alert timestamp.
5. Compare traffic volume against the normal baseline.

## Mitigation steps

1. Roll back the recent deployment if latency started after a release.
2. Scale replicas if the service is resource constrained.
3. Reduce traffic temporarily if a downstream dependency is saturated.
4. Restart unhealthy pods only if they show stuck threads or repeated errors.
5. Escalate to the owning team if the issue is caused by application logic or dependency behavior.

## Prevention

- Add latency SLOs and alert thresholds for p95/p99.
- Track dependency latency separately from application latency.
- Add dashboards that show latency, error rate, saturation, and traffic together.
- Include trace IDs in logs to make correlation faster.