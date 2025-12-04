import requests
import json

url = "https://app.ticketmaster.com/discovery/v2/events.json?countryCode=MX&apikey=HPuuWMPytWUlLhPFvQBGQSEUsg3JXdqr&size=1"
response = requests.get(url)
print(json.dumps(response.json(), indent=2))
