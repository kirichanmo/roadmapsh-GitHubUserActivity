import json
import requests
import sys

inputs = input().split(" ")

if inputs[0] != "github-activity" or len(inputs) != 2:
    sys.exit()


username = inputs[1]
url = f"https://api.github.com/users/{username}/events"

try:
    res = requests.get(url, timeout=10)
    res.raise_for_status()
except requests.exceptions.Timeout:
    print("Error: リクエストがタイムアウトしました")
    sys.exit(1)
except requests.exceptions.HTTPError:
    if res.status_code == 404:
        print(f"Error: ユーザー '{username}' が見つかりません")
    else:
        print(f"Error: HTTPエラー ({res.status_code})")
    sys.exit(1)
except requests.exceptions.RequestException as e:
    print(f"Error: {e}")
    sys.exit(1)

events = json.loads(res.text)
eventTypes = {"PushEvent":0,"PullRequestEvent":0}

for idx,event in enumerate(events):
    type = event["type"]

    if type in eventTypes:
        eventTypes[type] += 1
    

print("")
print("˚ ༘ ♡ ⋆˙ ꒰ა ♡ ໒꒱ ˚ ༘ ♡ ⋆˙ ˚ ༘ ♡ ⋆˙ ꒰ა ♡ ໒꒱ ˚ ༘ ♡ ⋆˙")
print(f"{username}'s Outputs💫")
print(f" - {eventTypes["PushEvent"]} Pushes🚀")
print(f" - {eventTypes["PullRequestEvent"]} PullRequests📦️")
print("˚ ༘ ♡ ⋆˙ ꒰ა ♡ ໒꒱ ˚ ༘ ♡ ⋆˙ ˚ ༘ ♡ ⋆˙ ꒰ა ♡ ໒꒱ ˚ ༘ ♡ ⋆˙")
