# GitHub Secrets

Configure these repository secrets before enabling production deployment.

| Secret | Purpose |
| --- | --- |
| `KUBE_CONFIG` | Base64-encoded kubeconfig for the target Kubernetes cluster. |

Create the kubeconfig secret locally:

```bash
cat ~/.kube/config | base64 | pbcopy
```

For Linux:

```bash
cat ~/.kube/config | base64 -w 0
```

Use a service account with least-privilege RBAC for real production deployments.
