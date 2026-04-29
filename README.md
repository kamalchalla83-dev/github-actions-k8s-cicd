# GitHub Actions Kubernetes CI/CD

Production-style DevOps project that demonstrates a complete CI/CD workflow for a containerized Python API deployed to Kubernetes with Helm.

This project is built to showcase practical DevOps skills:

- Docker image creation for a Flask API.
- Automated test and lint checks with GitHub Actions.
- Image publishing to GitHub Container Registry.
- Container vulnerability scanning with Trivy.
- Kubernetes deployment manifests.
- Helm-based release management.
- Health checks, readiness checks, resource limits, and autoscaling.

## Tech Stack

| Area | Tools |
| --- | --- |
| Application | Python, Flask, Gunicorn |
| CI/CD | GitHub Actions |
| Containers | Docker, GitHub Container Registry |
| Orchestration | Kubernetes |
| Packaging | Helm |
| Security | Trivy, non-root containers, read-only filesystem |
| Reliability | Liveness probes, readiness probes, HPA |

## Repository Structure

```text
.
├── app/                    # Flask API
├── tests/                  # Unit tests
├── k8s/                    # Raw Kubernetes manifests
├── helm/devops-demo/       # Helm chart
├── .github/workflows/      # CI/CD pipeline
└── docs/                   # Architecture and setup notes
```

## Local Development

Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

Run tests:

```bash
make test
```

Run lint:

```bash
make lint
```

Start the API:

```bash
make run
```

Visit:

```text
http://localhost:8080/health
```

## Docker

Build the image:

```bash
make docker-build IMAGE=devops-demo-api TAG=local
```

Run the container:

```bash
docker run --rm -p 8080:8080 devops-demo-api:local
```

## Kubernetes Deployment

Apply raw manifests:

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/
```

Check rollout:

```bash
kubectl rollout status deployment/devops-demo-api -n devops-demo
```

## Helm Deployment

Install or upgrade the chart:

```bash
helm upgrade --install devops-demo ./helm/devops-demo \
  --namespace devops-demo \
  --create-namespace \
  --set image.repository=ghcr.io/kamalchalla83-dev/devops-demo-api \
  --set image.tag=latest
```

Verify:

```bash
kubectl get pods -n devops-demo
kubectl get svc -n devops-demo
kubectl get hpa -n devops-demo
```

## CI/CD Pipeline

The GitHub Actions workflow performs:

1. Checkout source code.
2. Install Python dependencies.
3. Run Ruff lint checks.
4. Run Pytest tests.
5. Build Docker image.
6. Scan image with Trivy.
7. Push image to GitHub Container Registry.
8. Deploy to Kubernetes with Helm.
9. Verify rollout status.

Deployment requires the `KUBE_CONFIG` repository secret. See [docs/github-secrets.md](docs/github-secrets.md).

## Resume Talking Points

Use this project to describe hands-on DevOps experience:

- Built an end-to-end CI/CD pipeline using GitHub Actions for automated testing, image scanning, container publishing, and Kubernetes deployment.
- Packaged application deployment with Helm to support repeatable environment promotion.
- Implemented Kubernetes reliability practices including readiness probes, liveness probes, resource limits, and horizontal autoscaling.
- Applied DevSecOps practices using Trivy image scanning and restricted container security contexts.

## Next Improvements

- Add Terraform for EKS cluster provisioning.
- Add Prometheus metrics endpoint and Grafana dashboard.
- Add ArgoCD manifests for GitOps deployment.
- Add separate values files for dev, staging, and prod.
