# CrashLoopBackOff Runbook

## When to use this

Use this runbook when Kubernetes pods repeatedly restart and the deployment is not reaching a healthy ready state.

## Common symptoms

- Pods show `CrashLoopBackOff`
- Deployment is stuck during rollout
- Readiness checks are failing
- Container logs show startup errors
- A recent deployment changed image, config, secrets, or environment variables

## First checks

1. Check pod status and restart count.
2. Review container logs for the failing pod.
3. Check Kubernetes events for image pull, probe, config, or secret errors.
4. Validate environment variables, mounted secrets, and config maps.
5. Compare the current deployment with the last known working version.

## Useful commands

```bash
kubectl get pods -n <namespace>
kubectl describe pod <pod-name> -n <namespace>
kubectl logs <pod-name> -n <namespace>
kubectl rollout history deployment/<deployment-name> -n <namespace>