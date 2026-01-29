import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), "libs"))
from datetime import datetime, timezone
from flask import Flask, request, jsonify, render_template
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# MongoDB Configuration
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(MONGO_URI)
db = client["github_events_db"]
collection = db["events"]

# Helper to format timestamp
def get_utc_now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/webhook", methods=["POST"])
def webhook():
    event_type = request.headers.get("X-GitHub-Event")
    payload = request.json
    
    if not payload:
        return jsonify({"msg": "Invalid payload"}), 400

    event_data = None
    
    try:
        if event_type == "push":
            # Extract Push Event Data
            ref = payload.get("ref", "")
            if "refs/heads/" in ref:
                to_branch = ref.split("refs/heads/")[1]
            else:
                to_branch = "unknown"
                
            event_data = {
                "request_id": payload.get("after"), # Commit hash
                "author": payload.get("pusher", {}).get("name", "unknown"),
                "action": "PUSH",
                "from_branch": None, # Not applicable for push, usually same as to_branch
                "to_branch": to_branch,
                "timestamp": get_utc_now()
            }

        elif event_type == "pull_request":
            pr = payload.get("pull_request", {})
            action = payload.get("action")
            
            # Check for Merge Event (merged=True and action=closed)
            if action == "closed" and pr.get("merged") is True:
                event_data = {
                    "request_id": str(pr.get("id")),
                    "author": pr.get("user", {}).get("login", "unknown"),
                    "action": "MERGE",
                    "from_branch": pr.get("head", {}).get("ref"),
                    "to_branch": pr.get("base", {}).get("ref"),
                    "timestamp": get_utc_now()
                }
            elif action in ["opened", "reopened", "synchronize"]:
                event_data = {
                    "request_id": str(pr.get("id")),
                    "author": pr.get("user", {}).get("login", "unknown"),
                    "action": "PULL_REQUEST",
                    "from_branch": pr.get("head", {}).get("ref"),
                    "to_branch": pr.get("base", {}).get("ref"),
                    "timestamp": get_utc_now()
                }

        if event_data:
            collection.insert_one(event_data)
            return jsonify({"msg": "Event received and stored"}), 200
        else:
             # Ignored event type or action
            return jsonify({"msg": "Event ignored"}), 200

    except Exception as e:
        print(f"Error processing webhook: {e}")
        return jsonify({"error": "Internal Server Error"}), 500

@app.route("/events", methods=["GET"])
def get_events():
    # Fetch latest events, sort by _id (which contains timestamp info essentially) or just natural order since we insert time
    # User requested sort by timestamp. Our timestamp is string, so might not be perfect for sorting if format changes, but YYYY-MM-DD HH:MM:SS is sortable.
    # Better to sort by natural insertion order ($natural: -1) for "latest first" usually, or explicit sort.
    # Let's use the explicit timestamp field and helper sort.
    
    events_cursor = collection.find({}, {"_id": 0}).sort("timestamp", -1).limit(20)
    events = list(events_cursor)
    return jsonify(events)

if __name__ == "__main__":
    app.run(port=5000, debug=True)
