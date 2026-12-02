import sqlite3
from contextlib import closing
from time import time
from tabulate import tabulate


# Creates the table with the appropriate fields to store the logs
def create_table():
    with closing(sqlite3.connect("events.db")) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY,
                time TEXT NOT NULL,
                ip_address TEXT NOT NULL,
                host TEXT NOT NULL,
                event_type TEXT NOT NULL,
                message TEXT NOT NULL
            )
        """)
        connection.commit()


# Inserts events into the SQL table
def insert_event(ip_address, host, event_type, message):
    with closing(sqlite3.connect("events.db")) as connection:
        connection.execute(
            "INSERT INTO events (time, ip_address, host, event_type, message) VALUES (?, ?, ?, ?, ?)",
            (time(), ip_address, host, event_type, message),
        )
        connection.commit()


# Prints the table of all the logs
def view_events():
    with closing(sqlite3.connect("events.db")) as connection:
        rows = connection.execute(
            "SELECT time, ip_address, host, event_type FROM events"
        ).fetchall()

        headers = [column[0] for column in rows.description]
        print(tabulate(rows, headers=headers, tablefmt="grid"))