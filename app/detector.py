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