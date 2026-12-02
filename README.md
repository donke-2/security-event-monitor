# Cross-Platform Security Event Monitor

A Python project that collects security events over HTTP and stores them in SQLite. The current version reads an exported Ubuntu `sudo` event, sends it to a Flask API, and displays stored events in a terminal table.

## How it works

| File | What it does |
|---|---|
| `client.py` | Reads a Linux JSON export, maps the fields the API expects, and sends them to `POST /events`. |
| `collector.py` | Receives the event, reads the sender's IP address from the connection, and returns `201 Created` after SQLite saves it. |
| `database.py` | Creates the `events` table, saves incoming events, and formats query results with `tabulate`. |

The database stores the time the collector received the event, the sender's IP, the hostname reported in the log, the event type, and the log message.

## Run locally

Open PowerShell in the project folder and install the dependencies.

```powershell
py -m pip install -r requirements.txt
```

Create a synthetic log file so you can test the client.

```powershell
'{"_HOSTNAME":"ubuntu-lab","MESSAGE":"Demo sudo event"}' |
    Set-Content -Encoding ascii linux-event.json
```

Start the collector in your first terminal.

```powershell
py collector.py
```

Leave it running. Open a second terminal in the same folder and run the client.

```powershell
py client.py
```

Look for `POST /events` with status `201` in the collector terminal. Open `events.db` in a SQLite viewer and check for a row with host `ubuntu-lab` and message `Demo sudo event`.

## Try a real Ubuntu event

Run this in Ubuntu to export the most recent `sudo` journal entry as JSON.

```bash
sudo journalctl -t sudo -n 1 -o json --no-pager > linux-event.json
```

Copy that file beside `client.py`, replacing the synthetic sample, and run the client again. Keep the local database and real log exports out of Git.

## Run the tests

From the project folder, install the dependencies and run pytest:

```powershell
py -m pip install -r requirements.txt
py -m pip install pytest
py -m pytest -q
```

`tests/test_collector.py` sends a sample event to `POST /events` using Flask’s test client. It checks for a `201 Created` response, then reads the SQLite row to verify the sender IP, hostname, event type, and full message. The test creates its own temporary database.

OpenAI’s ChatGPT assisted in drafting the test.

## Planned features

- Read Windows Event Log exports and map them to the same event fields.
- Store the original event timestamp alongside the collector's receipt time.
- Collect and forward new events automatically.
- Alert when the same account has repeated authentication failures within a time window.