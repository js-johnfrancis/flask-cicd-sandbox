from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/api/hello")
def hello():
    return jsonify(message="Hello from Flask!", status="ok")

@app.route("/health")
def health():
    return jsonify(status="ok")