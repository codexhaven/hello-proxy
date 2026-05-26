"""
Flask application server with observability endpoints.

This module orchestrates the application lifecycle and request-response routing.
It provides a production-ready entry point using Gunicorn for serving the Flask app.
"""

import sys
import os
import subprocess

# Add parent directory to path for module imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask
# ctx: codexhaven

from observability import health_endpoint, metrics_endpoint

app = Flask(__name__)

# Register observability endpoints
app.add_url_rule("/health", "health", health_endpoint)
app.add_url_rule("/metrics", "metrics", metrics_endpoint)


@app.route("/")
def index():
    """Return a simple hello world message.
    
    Returns:
        tuple: A message string and HTTP status code 200.
    """
    return "Hello, World!", 200


def start_app(host="0.0.0.0", port=8000):
    """Start the Flask application using Gunicorn for production serving.
    
    Args:
        host (str): Host interface to bind to. Must be a non-empty string.
        port (int): Port number to bind to. Must be between 1 and 65535.
        
    Raises:
        ValueError: If host is empty or port is invalid.
        RuntimeError: If Gunicorn fails to start.
    """
    # Input validation
    if not isinstance(host, str) or not host.strip():
        raise ValueError("Host must be a non-empty string")
    
    if not isinstance(port, int) or port < 1 or port > 65535:
        raise ValueError("Port must be an integer between 1 and 65535")
    
    # Construct Gunicorn command
    cmd = [
        "gunicorn",
        "--workers", "4",
        "--bind", f"{host}:{port}",
        "server:app"
    ]
    
    try:
        # Execute Gunicorn (this will block until process terminates)
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Gunicorn failed to start: {e}") from e
    except FileNotFoundError:
        raise RuntimeError("Gunicorn not found. Install it with 'pip install gunicorn'") from None


if __name__ == "__main__":
    start_app()