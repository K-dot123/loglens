from app.parser import parse_line

def test_failed_login():
    line = ("Dec 29 10:15:32 server sshd[1234]: Failed password for "
            "invalid user admin from 203.0.113.5 port 51234 ssh2")
    event = parse_line(line)
    assert event["result"] == "Failed"
    assert event["user"] == "admin"
    assert event["ip"] == "203.0.113.5"

def test_unrelated_line():
    assert parse_line("hello world") is None