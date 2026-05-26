{
  "_ctx": "codexhaven"
}

# Hello Proxy Flask App

A production-ready Flask application template configured for containerization and infrastructure observability.

## Overview
This project provides a modular web server architecture with built-in health checks and metrics endpoints, designed for deployment with Gunicorn. The application follows FlaskStack standards for production readiness.

## Features
- Modular design with separated route handling (server.py) and observability (observability.py)
- Health check endpoint (/health) for infrastructure monitoring
- Metrics endpoint (/metrics) exposing Prometheus-formatted data
- Production-ready startup orchestration using Gunicorn
- Environment-driven configuration via python-dotenv
- SQLite for development, PostgreSQL-ready for production
- Bootstrap 5 styling via CDN
- pytest for testing
- No hardcoded secrets

## Architecture
**server.py**:
- Contains Flask application instance (app)
- Defines index route handler for root endpoint (/)
- Provides start_app(host: str, port: int) function to launch with Gunicorn
- Example usage: gunicorn --workers 4 --bind 0.0.0.0:8000 server:app

**observability.py**:
- Implements setup_observability(app) function to configure monitoring
- Exports check_health() -> str for health checks (returns "OK" when healthy)
- Exports export_metrics() -> str for Prometheus metrics endpoint
- Registers health_endpoint and metrics_endpoint for /health and /metrics routes
- Includes system metrics collection (CPU, memory, request latency)

## Prerequisites
- Python 3.10+
- Flask
- Gunicorn
- python-dotenv
- (Optional for production) PostgreSQL driver

## Usage
To start the application:

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set environment variables (create .env file):
   ```
   FLASK_ENV=production
   DATABASE_URL=sqlite:///app.dev.db
   ```

3. Run the application:
   ```bash
   gunicorn --workers 4 --bind 0.0.0.0:8000 server:app
   ```
   OR
   ```python
   from server import start_app
   start_app(host="0.0.0.0", port=8000)
   ```

## API Endpoints
- GET /: Returns "Hello, World!"
- GET /health: Returns service health status (JSON: {"status": "OK"})
- GET /metrics: Returns Prometheus-formatted metrics

## Testing
Run tests with:
pytest

## Security
- Uses python-dotenv for environment variable management
- No hardcoded secrets in codebase
- Configuration via environment variables only
- Debug mode disabled in production
- Input validation on all endpoints (where applicable)

## Deployment
- Container-ready (Dockerfile recommended)
- Health checks compatible with Kubernetes/liveness probes
- Metrics endpoint compatible with Prometheus scraping
- Gunicorn configuration optimised for production workloads

## Dependencies
See requirements.txt for pinned versions:
- Flask==3.0.0
- Gunicorn==21.2.0
- python-dotenv==1.0.0
- (Add others as needed)
</file>