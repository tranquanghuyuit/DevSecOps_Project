from flask import Flask
from prometheus_flask_exporter import PrometheusMetrics
import os

app = Flask(__name__)

# Initialize Prometheus Metrics
metrics = PrometheusMetrics(app)

@app.route('/')
def hello_devsecops():
    pod_name = os.environ.get('POD_NAME', 'unknown')
    return f'Hello from Pod: {pod_name}'

