import json
import os
from pathlib import Path


DEFAULT_DATA_FILE = (
    Path(__file__).resolve().parent.parent / "data" / "stalls.json"
)


def get_data_file():
    return Path(os.getenv("STALLS_DATA_FILE", DEFAULT_DATA_FILE))


def load_data():
    with get_data_file().open("r", encoding="utf-8") as file:
        return json.load(file)


def save_data(data):
    with get_data_file().open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def get_stalls():
    data = load_data()
    return data["stalls"]


def create_stall(stall):
    data = load_data()

    stalls = data["stalls"]

    new_id = max((item["id"] for item in stalls), default=0) + 1

    stall["id"] = new_id
    stalls.append(stall)

    save_data(data)

    return stall


def get_stall(stall_id):
    data = load_data()

    for stall in data["stalls"]:
        if stall["id"] == stall_id:
            return stall

    return None