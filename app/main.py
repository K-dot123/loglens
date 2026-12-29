from fastapi import FastAPI, UploadFile, HTTPException
from app.parser import parse_line
from app.database import save_events
from app.detector import find_brute_force, find_success_after_failures, find_many_usernames

app = FastAPI(title="LogLens")

@app.post("/upload")
def upload(file: UploadFile):
    data = file.file.read(1_000_001)
    if len(data) > 1_000_000:
        raise HTTPException(status_code=413, detail="File is bigger than 1 MB")
    text = data.decode("utf-8", errors="replace")

    events = []
    for line in text.splitlines():
        event = parse_line(line)
        if event is not None:
            events.append(event)

    if not events:
        raise HTTPException(status_code=400, detail="No SSH login lines found")

    save_events(events)

    return {
        "login_events": len(events),
        "brute_force": find_brute_force(events),
        "success_after_failures": find_success_after_failures(events),
        "many_usernames": find_many_usernames(events),
    }