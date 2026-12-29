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

def test_cut_off_line():
    assert parse_line("Failed password for root") is None

def test_bad_time():
    line = "Xyz 99 10:00:00 server sshd[1]: Failed password for root from 203.0.113.5 port 50001 ssh2"
    assert parse_line(line) is None