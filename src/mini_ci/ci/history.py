import os
from datetime import datetime

from ..files.exceptions import FileCorrupted, FileNotFound
from ..files.yaml_file import YamlFile

HISTORY_FILE = os.path.join(".mini_ci", "runs.yaml")


def open_history(path=HISTORY_FILE):
    """Open the history file. Missing: create it. Corrupted: keep it as <path>.broken and start a new one."""
    try:
        f = YamlFile(path)
        f.read_all()  # make sure it is readable
        return f
    except FileNotFound:
        print(f"{path} not found, creating it")
    except FileCorrupted:
        print(f"{path} is corrupted, saving it as {path}.broken and starting a new one")
        os.replace(path, path + ".broken")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").close()
    return YamlFile(path)


def record_run(pipeline_name, results):
    open_history().append({
        "pipeline": pipeline_name,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "ok": all(r["ok"] for r in results),
        "steps": results,
    })


def show_history():
    runs = [r for r in open_history().read_all() if r]
    if not runs:
        print("No runs yet")
    for r in runs:
        print(f"{r['date']}  {'✔' if r['ok'] else '✘'}  {r['pipeline']}  ({len(r['steps'])} steps)")
