from flask import Blueprint, jsonify
from config.db import collection

events_bp = Blueprint("events", __name__)

@events_bp.route("/events", methods=["GET"])
def events():
    data = list(collection.find({}, {"_id": 0}).sort("timestamp", -1))
    return jsonify(data)