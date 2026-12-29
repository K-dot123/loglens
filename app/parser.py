import re

PATTERN = re.compile(
    r"^(?P<time>\w{3}\s+\d+\s[\d:]{8}) \S+ sshd\[\d+\]: "
    r"(?P<result>Failed|Accepted) password for (?:invalid user )?"
    r"(?P<user>\S+) from (?P<ip>\S+) port \d+"
)

def parse_line(line):
    match = PATTERN.match(line)
    if match is None:
        return None  # not a login attempt
    return match.groupdict()