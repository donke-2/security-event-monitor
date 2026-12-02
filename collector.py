from database import create_table
from flask import Flask, request
from tabulate import tabulate

from database import insert_event, view_events

app = Flask(__name__)


# Runs when the event is recieved from the client
@app.post("/events")
def recieve_event():

    # defines the JSON that was sent by the request
    event = request.get_json()

    # Save the event fields from the HTTP request and the sender's IP to SQLite.
    insert_event(
        request.remote_addr,
        event["host"],
        event["event_type"],
        event["message"]
    )

    return {"status": "saved"}, 201


def main():
    create_table()


    # Hosts the server to recieve the logs from the client
    app.run(host="127.0.0.1", port=5000)


    # Prints the table of all the logs
    view_events()

if __name__ == "__main__":
    main()