# Database Connection Errors Runbook

## When to use this

Use this runbook when an application is showing database connection timeouts, connection pool saturation, elevated latency, or increased 5xx errors related to database calls.

## Common symptoms

- API latency increases suddenly
- Error logs show connection timeout or pool exhaustion
- Database connection pool usage is close to maximum
- 5xx errors increase for services depending on the database
- Application pods are healthy, but requests are slow or failing

## First checks

1. Check whether the issue started after a deployment or configuration change.
2. Review application logs for timeout, refused connection, or pool saturation messages.
3. Check database health, CPU, memory, storage, and active connections.
4. Validate DNS resolution and network connectivity from the application to the database.
5. Compare current latency and error rate against the normal baseline.

## Mitigation steps

1. Roll back the latest deployment if the issue started immediately after release.
2. Restart only the impacted application pods if connections appear stuck.
3. Scale application replicas carefully if traffic increased and database capacity is healthy.
4. Tune connection pool settings only after confirming the database can handle additional load.
5. Escalate to the database/platform team if saturation is happening at the database layer.

## Prevention

- Add alerts for connection pool saturation before user impact.
- Include database dependency health in service dashboards.
- Review connection timeout and retry settings during release readiness.
- Add runbook links directly to alerts.