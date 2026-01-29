import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), "libs"))
import requests
import json
import time

WEBHOOK_URL = "http://localhost:5000/webhook"

def send_event(event_type, payload):
    headers = {
        "Content-Type": "application/json",
        "X-GitHub-Event": event_type
    }
    try:
        response = requests.post(WEBHOOK_URL, json=payload, headers=headers)
        print(f"Sent {event_type}: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Failed to send {event_type}: {e}")

def simulate_push():
    payload = {
        "ref": "refs/heads/main",
        "after": "a1b2c3d4e5f6",
        "pusher": {
            "name": "dev_user"
        }
    }
    send_event("push", payload)

def simulate_pr_open():
    payload = {
        "action": "opened",
        "pull_request": {
            "id": 101,
            "user": {"login": "collab_user"},
            "head": {"ref": "feature-branch"},
            "base": {"ref": "main"},
            "merged": False
        }
    }
    send_event("pull_request", payload)

def simulate_pr_merge():
    payload = {
        "action": "closed",
        "pull_request": {
            "id": 101,
            "user": {"login": "collab_user"},
            "head": {"ref": "feature-branch"},
            "base": {"ref": "main"},
            "merged": True
        }
    }
    send_event("pull_request", payload)

if __name__ == "__main__":
    print("Simulating GitHub Events...")
    simulate_push()
    time.sleep(1)
    simulate_pr_open()
    time.sleep(1)
    simulate_pr_merge()
    print("Done!")
