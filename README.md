{
  "_ctx": "codexhaven"
}

# Hello Proxy Flask App

A production-ready Flask application template configured for containerization and infrastructure observability.

## Overview
This project provides a modular web server architecture with built-in health checks and metrics endpoints, designed for deployment with Gunicorn.

## Features
- Modular design with separated route handling and observability.
- Health check endpoint (`/health`) for infrastructure monitoring.
- Metrics endpoint (`/metrics`) exposing Prometheus-formatted data.
- Production-ready startup orchestration using Gunicorn.

## Architecture
- `server.py`: Main Flask application entry point, lifecycle management, and core routing.
- `observability.py`: Observability logic including system health and metrics collection.

## Prerequisites
- Python 3.x
- Flask
- Gunicorn (for production serving)

## Usage
To start the application, use the provided `start_app` function or run the following command directly:

gunicorn --workers 4 --bind 0.0.0.0:8000 server:app

## API Endpoints
- `GET /`: Returns "Hello, World!".
- `GET /health`: Returns service health status.
- `GET /metrics`: Returns application performance metrics.