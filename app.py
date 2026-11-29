from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "ok", "service": "flask-api"}), 200


@app.route("/", methods=["GET"])
def index():
    return jsonify({"message": "Hello from Flask behind uWSGI Emperor and NGINX!"}), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)