IMAGE ?= ghcr.io/kamalchalla83-dev/devops-demo-api
TAG ?= latest

.PHONY: install test lint run docker-build docker-run

install:
	python -m pip install -r requirements-dev.txt

test:
	pytest -q

lint:
	ruff check .

run:
	gunicorn --bind 0.0.0.0:8080 app.main:app

docker-build:
	docker build -t $(IMAGE):$(TAG) .

docker-run:
	docker run --rm -p 8080:8080 $(IMAGE):$(TAG)
