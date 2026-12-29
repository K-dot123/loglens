from datetime import datetime, timedelta

def find_brute_force(events):
    failures = {}

    # group the failure times by IP address
    for event in events:
        if event["result"] == "Failed":
            ip = event["ip"]
            if ip not in failures:
                failures[ip] = []
            time = datetime.strptime("2026 " + event["time"], "%Y %b %d %H:%M:%S")
            failures[ip].append(time)

    attackers = []
    for ip, times in failures.items():
        times.sort()
        # compare each failure with the 4th one after it
        for i in range(len(times) - 4):
            if times[i + 4] - times[i] <= timedelta(minutes=10):
                attackers.append(ip)
                break

    return attackers

def find_success_after_failures(events):
    fail_count = {}
    suspicious = []

    for event in events:
        ip = event["ip"]
        if event["result"] == "Failed":
            fail_count[ip] = fail_count.get(ip, 0) + 1
        elif fail_count.get(ip, 0) >= 5 and ip not in suspicious:
            suspicious.append(ip)

    return suspicious

def find_many_usernames(events):
    users = {}

    for event in events:
        ip = event["ip"]
        if ip not in users:
            users[ip] = set()
        users[ip].add(event["user"])

    suspicious = []
    for ip, names in users.items():
        if len(names) >= 3:
            suspicious.append(ip)

    return suspicious