import os

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def home():
    return "<h1>Python web app</h1><p>The application is running.</p>"


@app.get("/health")
def health():
    return jsonify(status="healthy")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
