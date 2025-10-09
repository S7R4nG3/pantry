.PHONY: help install test local build build-backend build-frontend up down restart logs clean test-docker


# Local development targets
install:
	pip install -e .

test:
	pip install -r ./tests/requirements.txt
	pytest -vvv --cache-clear ./tests/unit/

# Docker build targets
build: build-backend build-frontend
	@echo "All containers built successfully"

build-backend:
	@echo "Building backend container..."
	docker build -f src/Dockerfile.backend -t pantry-backend:latest .

build-frontend:
	@echo "Building frontend container..."
	docker build -f src/Dockerfile.frontend -t pantry-frontend:latest .

update: down build-backend build-frontend up
	@echo "Containers have been updated!"

up:
	docker compose up -d

down:
	docker compose down

# Test in Docker
test-docker:
	@echo "Running tests in Docker container..."
	docker run --rm \
		-v $(PWD):/app \
		-w /app \
		pantry-backend:latest \
		sh -c "pip install -r ./tests/requirements.txt && pytest -vvv --cache-clear ./tests/unit/"

# Cleanup
clean:
	@echo "Cleaning up Docker resources..."
	docker-compose down -v
	docker rmi pantry-backend:latest pantry-frontend:latest 2>/dev/null || true
	@echo "Cleanup complete"
