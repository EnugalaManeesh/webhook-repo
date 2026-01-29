from flask import Blueprint, request, jsonify
from config.db import collection
from utils.formatter import format_event

webhook_bp = Blueprint("webhook", __name__)

@webhook_bp.route("/webhook", methods=["POST"])
def webhook():
    event = request.headers.get("X-GitHub-Event")
    payload = request.json
    data = format_event(event, payload)
    if data:
        collection.insert_one(data)
    return jsonify({"status": "ok"})