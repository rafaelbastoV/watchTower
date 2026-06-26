from __future__ import annotations

import json
from pathlib import Path


STATE_PATH = Path("data/state.json")


def load_state(state_path: Path = STATE_PATH) -> dict[str, str]:
    if not state_path.exists():
        return {}

    with state_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_state(
    state: dict[str, str],
    state_path: Path = STATE_PATH,
) -> None:
    state_path.parent.mkdir(parents=True, exist_ok=True)

    with state_path.open("w", encoding="utf-8") as file:
        json.dump(state, file, ensure_ascii=False, indent=2)
        file.write("\n")
