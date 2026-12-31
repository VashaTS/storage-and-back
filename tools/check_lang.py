#!/usr/bin/env python3
"""Fail if zh_cn.json, de_de.json, fr_fr.json (and any other lang file) do not have the same keys as en_us.json."""
import json
import sys
from pathlib import Path

LANG_DIR = Path("src/main/resources/assets/storageback/lang")
EN_PATH = LANG_DIR / "en_us.json"
REQUIRED = ("zh_cn.json", "de_de.json", "fr_fr.json")


def load(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise SystemExit(f"{path} must be a JSON object")
    return data


def main() -> None:
    if not EN_PATH.is_file():
        raise SystemExit(f"missing {EN_PATH}")
    for name in REQUIRED:
        path = LANG_DIR / name
        if not path.is_file():
            raise SystemExit(f"missing {path}")

    english = load(EN_PATH)
    english_keys = set(english)
    errors: list[str] = []

    for path in sorted(LANG_DIR.glob("*.json")):
        data = load(path)
        keys = set(data)
        missing = sorted(english_keys - keys)
        extra = sorted(keys - english_keys)
        empty = sorted(key for key, value in data.items() if not str(value).strip())
        if missing or extra or empty:
            errors.append(f"{path.name}: missing={missing} extra={extra} empty={empty}")

    for name in REQUIRED:
        data = load(LANG_DIR / name)
        if set(data) != english_keys:
            errors.append(f"{name} key set differs from en_us.json")

    if errors:
        raise SystemExit("Language key sets differ from en_us.json:\n" + "\n".join(errors))

    files = ", ".join(path.name for path in sorted(LANG_DIR.glob("*.json")))
    print(f"Language key sets match en_us.json ({len(english_keys)} keys): {files}")


if __name__ == "__main__":
    main()
    sys.exit(0)
