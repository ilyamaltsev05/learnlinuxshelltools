import json
import uuid
from pathlib import Path

import requests

PROGRESS_FILE = Path.home() / ".learnlinux" / "progress.json"
SERVER_URL = "http://80.64.31.245:8000/progress"


def load() -> dict:
    if PROGRESS_FILE.exists():
        return json.loads(PROGRESS_FILE.read_text())
    data = {"user_id": str(uuid.uuid4()), "solved": []}
    _save(data)
    return data


def mark_solved(task_name: str) -> None:
    data = load()
    if task_name not in data["solved"]:
        data["solved"].append(task_name)
        _save(data)
    _send(data)


def _save(data: dict) -> None:
    PROGRESS_FILE.parent.mkdir(parents=True, exist_ok=True)
    PROGRESS_FILE.write_text(json.dumps(data))


def _send(data: dict) -> None:
    try:
        r = requests.post(SERVER_URL, json=data, timeout=3)
        print(r.status_code, r.text)
    except Exception:
        pass
