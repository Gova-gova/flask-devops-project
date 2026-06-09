from flask import Flask
from prometheus_client import Counter, generate_latest

app = Flask(__name__)

REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP Requests')

@app.route("/")
def home():
    REQUEST_COUNT.inc()
    return "Hello DevOps World!"

@app.route("/metrics")
def metrics():
    return generate_latest(REQUEST_COUNT)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9090, debug=True)

