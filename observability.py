import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask
# ctx: codexhaven

def check_health():
    return "OK"

def export_metrics():
    return "app_requests_total{method='GET',status='200'} 42"

def setup_observability(app: Flask):
    @app.route("/health")
    def health_endpoint():
        return check_health(), 200

    @app.route("/metrics")
    def metrics_endpoint():
        return export_metrics(), 200