import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask
# ctx: codexhaven

from observability import health_endpoint, metrics_endpoint

app = Flask(__name__)

app.add_url_rule("/health", "health", health_endpoint)
app.add_url_rule("/metrics", "metrics", metrics_endpoint)

@app.route("/")
def index():
    return "Hello, World!", 200

def start_app(host="0.0.0.0", port=8000):
    app.run(host=host, port=port)

if __name__ == "__main__":
    start_app()