from datetime import datetime, timezone

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(
        {
            "service": "devops-demo-api",
            "status": "running",
            "message": "Deployed with Docker, Kubernetes, Helm, and GitHub Actions",
        }
    )


@app.get("/health")
def health():
    return jsonify(
        {
            "status": "healthy",
            "checked_at": datetime.now(timezone.utc).isoformat(),
        }
    )


@app.get("/ready")
def ready():
    return jsonify({"status": "ready"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
