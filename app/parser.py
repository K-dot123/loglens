def parse_line(line):
    is_failed = "Failed password for" in line
    is_accepted = "Accepted password for" in line

    if not is_failed and not is_accepted:
        return None

    words = line.split()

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