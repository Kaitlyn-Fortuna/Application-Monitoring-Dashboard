from flask import Flask
from prometheus_client import Counter, Summary, generate_latest

app = Flask(__name__)

REQUEST_COUNT = Counter('request_count', 'Total HTTP requests')
REQUEST_LATENCY = Summary('request_latency_seconds', 'Request latency in seconds')

@app.route('/')
def index():
    with REQUEST_LATENCY.time():
        REQUEST_COUNT.inc()
        return "Hello, Monitoring!"

@app.route('/metrics')
def metrics():
    return generate_latest()

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
