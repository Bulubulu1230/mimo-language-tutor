"""
MIMO Language Tutor — Flask Web Application
"""

import os
import asyncio
import logging
from flask import Flask, request, jsonify, render_template
from src.core.engine import LanguageTutorEngine

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
engine = LanguageTutorEngine()


@app.route("/")
def index():
    return render_template("index.html", title="MIMO Language Tutor", tagline="AI Language Conversation Tutor")


@app.route("/api/process", methods=["POST"])
def api_process():
    data = request.get_json()
    if not data or "input" not in data:
        return jsonify({"error": "Missing 'input' field"}), 400
    result = asyncio.run(engine.process(data))
    return jsonify(result)

    @app.route("/api/chat", methods=["POST"])
    def api_chat():
        """Chat in target language"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)

    @app.route("/api/languages", methods=["GET"])
    def api_languages():
        """List languages"""
        return jsonify({"status": "ok", "history": engine.get_history()})

    @app.route("/api/correct", methods=["POST"])
    def api_correct():
        """Correct text"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)


@app.route("/api/health")
def api_health():
    return jsonify({"status": "healthy", "model": "MiMo-V2.5", "name": "MIMO Language Tutor"})


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("DEBUG", "false").lower() == "true"
    logger.info(f"Starting MIMO Language Tutor on port {port}")
    app.run(host="0.0.0.0", port=port, debug=debug)
