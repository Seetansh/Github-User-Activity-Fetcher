import sys
import urllib.request
import urllib.error
import json

def fetch_github_user_activity(username):
    url = f"https://api.github.com/users/{username}/events"

    try:
        with urllib.request.urlopen(url) as res:
            if res.getcode() == 200:
                data = json.loads(res.read())
                display_activity(data, username)

    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"User '{username}' not found.")
        else:
            print(f"HTTP error occurred: {e.code}")
    except urllib.error.URLError as e:
        print(f"URL error occurred: {e.reason}")

def display_activity(events, username):
    if not events:
        print(f"No recent activity found for user: {username}")
        return
    
    print("Output:")
    for event in events:
        event_type = event.get("type")
        repo_name = event.get("repo", {}).get("name")
        payload = event.get("payload", {})

        if event_type == "PushEvent":
            commit_count = len(payload.get("commits", []))
            print(f"- Pushed {commit_count} commit(s) to {repo_name}")
        
        elif event_type == "IssuesEvent":
            action = payload.get("action")
            print(f"- {action.capitalize()} a new issue in {repo_name}")

        elif event_type == "WatchEvent":
            print(f"- Starred {repo_name}")
        
        elif event_type == "CreateEvent":
            ref_type = payload.get("ref_type")
            print(f"- Created a new {ref_type} in {repo_name}")

        else:
            clean_type = event_type.replace("Event", " ")
            print(f"- {clean_type} activity in {repo_name}")



if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <github_username>")
        sys.exit(1)

    fetch_github_user_activity(sys.argv[1])
