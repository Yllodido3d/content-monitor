import os

SNAPSHOT_DIR = "snapshots"


def save_snapshot(name, text):
    os.makedirs(SNAPSHOT_DIR, exist_ok=True)

    path = os.path.join(SNAPSHOT_DIR, f"{name}.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def load_snapshot(name):
    path = os.path.join(SNAPSHOT_DIR, f"{name}.txt")

    if not os.path.exists(path):
        return None

    with open(path, "r", encoding="utf-8") as f:
        return f.read()
