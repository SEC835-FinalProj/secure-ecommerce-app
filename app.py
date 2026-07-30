"""Minimal Flask entry point for secure-ecommerce-app.

Kept intentionally small: this repository exists to demonstrate a secure GitHub
collaboration workflow (branch protection, mandatory reviews, automated
scanning), not to build out the full e-commerce application.
"""

from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    username = data.get("username", "")
    password = data.get("password", "")

    # Validate input before it is used anywhere downstream.
    if not isinstance(username, str) or not isinstance(password, str):
        return jsonify({"error": "invalid input"}), 400
    if not username or not password:
        return jsonify({"error": "username and password are required"}), 400
    # Bound input length to reduce abuse from oversized payloads.
    if len(username) > 100 or len(password) > 200:
        return jsonify({"error": "input too long"}), 400

    # Real authentication (parameterized DB lookup, hashed password check) would
    # go here. Placeholder response only.
    return jsonify({"message": f"login received for {username}"}), 200


if __name__ == "__main__":
    # Bind to localhost only; avoids exposing the dev server on all interfaces.
    app.run(host="127.0.0.1", port=5000)
