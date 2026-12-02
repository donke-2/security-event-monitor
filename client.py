import requests
import json


# Read one exported Linux log entry from the JSON file.
with open("linux-event.json", encoding="utf-8") as file:
    log = json.load(file)


# Map the Linux log fields to the keys the collector expects.
event = {
    "host": log["HOSTNAME"],
    "message": log["MESSAGE"],
    "event_type": "linux_sudo",
}


# Send the event as JSON in the POST request body.
response = requests.post(
    "http://127.0.0.1:5000/events",
    json=event,
    timeout=5,
)

