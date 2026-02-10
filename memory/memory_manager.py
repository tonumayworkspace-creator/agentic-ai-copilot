import json
from pathlib import Path

MEMORY_FILE = Path("memory/memory_store.json")


class MemoryManager:
    def __init__(self):
        if not MEMORY_FILE.exists():
            MEMORY_FILE.write_text(json.dumps({"runs": []}, indent=2))

    def save_run(self, data: dict):
        content = json.loads(MEMORY_FILE.read_text())
        content["runs"].append(data)
        MEMORY_FILE.write_text(json.dumps(content, indent=2))

    def get_all_runs(self):
        return json.loads(MEMORY_FILE.read_text())["runs"]
