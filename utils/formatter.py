from datetime import datetime

def utc_now():
    return datetime.utcnow().strftime("%d %B %Y - %I:%M %p UTC")

def format_event(event, payload):
    if event == "push":
        return {
            "request_id": payload["after"],
            "author": payload["pusher"]["name"],
            "action": "PUSH",
            "from_branch": "",
            "to_branch": payload["ref"].split("/")[-1],
            "timestamp": utc_now()
        }

    if event == "pull_request":
        pr = payload["pull_request"]
        action = "MERGE" if pr.get("merged") else "PULL_REQUEST"
        return {
            "request_id": str(pr["id"]),
            "author": pr["user"]["login"],
            "action": action,
            "from_branch": pr["head"]["ref"],
            "to_branch": pr["base"]["ref"],
            "timestamp": utc_now()
        }
    return None