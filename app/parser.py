from datetime import datetime
def parse_line(line):
    is_failed = "Failed password for" in line
    is_accepted = "Accepted password for" in line

    if not is_failed and not is_accepted:
        return None

    words = line.split()
        # skip broken or cut-off lines
    if len(words) < 14 or words[-5] != "from" or words[-3] != "port":
        return None

    try:
        datetime.strptime("2026 " + " ".join(words[0:3]), "%Y %b %d %H:%M:%S")
    except ValueError:
        return None

    if is_failed:
        result = "Failed"
    else:
        result = "Accepted"

    return {
        "time": " ".join(words[0:3]),
        "result": result,
        "user": words[-6],
        "ip": words[-4],
    }