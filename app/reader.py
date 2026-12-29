from app.parser import parse_line

def read_log(path):
    events = []
    skipped = 0
    with open(path, encoding="utf-8", errors="replace") as file:
        for line in file:
            event = parse_line(line)
            if event is None:
                skipped += 1
            else:
                events.append(event)
    return events, skipped

if __name__ == "__main__":
    events, skipped = read_log("sample.log")
    for event in events:
        print(event["result"], event["user"], event["ip"])
    print(f"{len(events)} login events, {skipped} skipped")