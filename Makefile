.PHONY: help install install-dev run test clean docker-up docker-down

help:
	@echo "Available commands:"
	@echo "  make install      - Install production dependencies"
	@echo "  make install-dev  - Install development dependencies"
	@echo "  make run          - Run the FastAPI application"
	@echo "  make test         - Run tests"
	@echo "  make clean        - Clean up cache and temporary files"
	@echo "  make docker-up    - Start MongoDB using Docker Compose"
	@echo "  make docker-down  - Stop MongoDB Docker containers"

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements.txt
	pip install -r requirements-dev.txt

run:
	python main.py

test:
	pytest tests/ -v

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true

docker-up:
	docker-compose up -d
	@echo "MongoDB is running at localhost:27017"
	@echo "Mongo Express is running at http://localhost:8081"

docker-down:
	docker-compose down
