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