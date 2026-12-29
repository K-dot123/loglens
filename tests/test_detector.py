from app.detector import find_brute_force

def make_failures(minutes):
    events = []
    for minute in minutes:
        events.append({"time": f"Dec 29 10:{minute:02}:00", "result": "Failed", "ip": "203.0.113.5"})
    return events

def test_four_failures_is_quiet():
    assert find_brute_force(make_failures([1, 2, 3, 4])) == []

def test_five_failures_raises_alert():
    assert find_brute_force(make_failures([1, 2, 3, 4, 5])) == ["203.0.113.5"]

def test_slow_failures_are_quiet():
    assert find_brute_force(make_failures([0, 10, 20, 30, 40])) == []

from app.detector import find_success_after_failures, find_many_usernames

def make_event(result, user):
    return {"result": result, "user": user, "ip": "203.0.113.5"}

def test_success_after_five_failures():
    events = [make_event("Failed", "root")] * 5 + [make_event("Accepted", "root")]
    assert find_success_after_failures(events) == ["203.0.113.5"]

def test_success_after_one_failure_is_quiet():
    events = [make_event("Failed", "root"), make_event("Accepted", "root")]
    assert find_success_after_failures(events) == []

def test_three_usernames_raises_alert():
    events = [make_event("Failed", name) for name in ["root", "admin", "test"]]
    assert find_many_usernames(events) == ["203.0.113.5"]

def test_same_username_is_quiet():
    events = [make_event("Failed", "root")] * 3
    assert find_many_usernames(events) == []