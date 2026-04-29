# Architecture

```mermaid
flowchart LR
    dev[Developer] --> pr[Pull Request]
    pr --> ci[Test and Lint]
    ci --> build[Docker Build]
    build --> scan[Trivy Image Scan]
    scan --> registry[GitHub Container Registry]
    registry --> helm[Helm Upgrade]
    helm --> k8s[Kubernetes Cluster]
    k8s --> hpa[HPA]
    k8s --> probes[Liveness and Readiness Probes]
```

## Deployment Flow

1. A pull request runs Python tests and Ruff linting.
2. A merge to `main` builds a Docker image.
3. The image is scanned with Trivy before deployment.
4. The image is pushed to GitHub Container Registry.
5. Helm deploys the new image to Kubernetes.
6. `kubectl rollout status` verifies the release.

## Reliability Features

- Health and readiness endpoints.
- Kubernetes readiness and liveness probes.
- CPU and memory requests and limits.
- Horizontal Pod Autoscaler.
- Non-root container runtime.
- Read-only container filesystem.
