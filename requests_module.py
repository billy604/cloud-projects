import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://itunes.apple.com/search?entity/song&limit=5&term=" + sys.argv[1])
#print(json.dumps(response.json(), indent=4))

o = response.json()
# for results in o["results"]:
#     print(results["trackName"])

for result in o.get("results", []):
    # This will print the name if it exists, or "Unknown Track" if it doesn't
    name = result.get("trackName", "Unknown Track")
    print(name)