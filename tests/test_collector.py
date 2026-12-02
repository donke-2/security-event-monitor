# This test was drafted with assistance from OpenAI's ChatGPT.

import sqlite3
from contextlib import closing

from collector import app
from database import create_table


def test_post_event_saves_event_to_sqlite(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    create_table()

    event = {
        "host": "ubuntu-lab",
        "event_type": "linux_sudo",
        "message": "Demo sudo event",
    }

    with app.test_client() as client:
        response = client.post("/events", json=event)

    assert response.status_code == 201

    with closing(sqlite3.connect(tmp_path / "events.db")) as connection:
        rows = connection.execute(
            "SELECT ip_address, host, event_type, message FROM events"
        ).fetchall()

    assert rows == [
        ("127.0.0.1", "ubuntu-lab", "linux_sudo", "Demo sudo event"),
    ]