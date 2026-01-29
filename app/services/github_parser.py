from datetime import datetime


# Parse push payload
def parse_push(payload):
    return {
        "request_id": payload["head_commit"]["id"],
        "author": payload["pusher"]["name"],
        "action": "PUSH",
        "from_branch": None,
        "to_branch": payload["ref"].split("/")[-1],
        "timestamp": payload["head_commit"]["timestamp"]
    }


# Parse pull request payload
def parse_pull_request(payload):
    pr = payload["pull_request"]

    base_data = {
        "request_id": str(pr["id"]),
        "author": pr["user"]["login"],
        "from_branch": pr["head"]["ref"],
        "to_branch": pr["base"]["ref"],
        "timestamp": pr["created_at"]
    }

    # Mark merges when PR closed and merged
    if payload["action"] == "closed" and pr["merged"]:
        base_data["action"] = "MERGE"
        base_data["timestamp"] = pr["merged_at"]
    else:
        base_data["action"] = "PULL_REQUEST"

    return base_data
