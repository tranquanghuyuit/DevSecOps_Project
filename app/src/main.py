from flask import Flask
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)

# Initialize Prometheus Metrics
metrics = PrometheusMetrics(app)

@app.route('/')
def hello_devsecops():
    return 'Hello, DevSecOps!'

