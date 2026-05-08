import json
import os

DATABASE_FILE = "data/database.json"


def save_data(users, properties, favorites):
    data = {
        "users": [u.__dict__ for u in users],
        "properties": [p.__dict__ for p in properties],
        "favorites": [f.__dict__ for f in favorites],
    }
    with open(DATABASE_FILE, "w") as f:
        json.dump(data, f, indent=4)
    print("Data saved successfully!")


def load_data():
    if not os.path.exists(DATABASE_FILE):
        return [], [], []

    with open(DATABASE_FILE, "r") as f:
        data = json.load(f)

    return data["users"], data["properties"], data["favorites"]