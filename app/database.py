import sqlite3
from app.reader import read_log

def save_events(events):
    connection = sqlite3.connect("loglens.db")
    connection.execute("CREATE TABLE IF NOT EXISTS events (time TEXT, result TEXT, user TEXT, ip TEXT)")
    connection.execute("DELETE FROM events")  # start fresh, so no duplicates

    for event in events:
        connection.execute(
            "INSERT INTO events VALUES (?, ?, ?, ?)",
            (event["time"], event["result"], event["user"], event["ip"]),
        )

    connection.commit()
    connection.close()

def get_failed_logins():
    connection = sqlite3.connect("loglens.db")
    rows = connection.execute("SELECT user, ip FROM events WHERE result = 'Failed'").fetchall()
    connection.close()
    return rows

if __name__ == "__main__":
    events, skipped = read_log("sample.log")
    save_events(events)
    for user, ip in get_failed_logins():
        print("Failed login:", user, "from", ip)