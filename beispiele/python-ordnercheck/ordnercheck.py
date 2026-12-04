#!/usr/bin/env python3
"""List newly added top-level Markdown filenames in a demo folder."""
import argparse
import json
import os
from pathlib import Path
import tempfile

STATE_NAME = ".dot-demo-state.json"
MAX_STATE_BYTES = 1_000_000


def previous_names(state):
    if state.is_symlink():
        raise ValueError("The state file must not be a symbolic link.")
    if not state.exists():
        return None
    if not state.is_file() or state.stat().st_size > MAX_STATE_BYTES:
        raise ValueError("Unexpected state file type or size.")
    data = json.loads(state.read_text(encoding="utf-8"))
    if (not isinstance(data, dict) or data.get("version") != 1
            or not isinstance(data.get("files"), list)
            or not all(isinstance(s, str) for s in data["files"])):
        raise ValueError("Unrecognized state file; nothing was overwritten.")
    return set(data["files"])


def save_names(state, names):
    payload = json.dumps({"version": 1, "files": sorted(names)},
                         ensure_ascii=True) + "\n"
    if len(payload) > MAX_STATE_BYTES:
        raise ValueError("Too many filenames for this small local demo.")
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8",
                                         dir=state.parent, delete=False) as tmp:
            tmp_path = Path(tmp.name)
            tmp.write(payload)
        os.replace(tmp_path, state)
    finally:
        if tmp_path is not None:
            tmp_path.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="A demo directory you own")
    parser.add_argument("--save", action="store_true",
                        help="Explicitly save the current filenames as the next baseline")
    args = parser.parse_args()
    try:
        if args.folder.is_symlink():
            raise ValueError("Choose a real demo directory, not a symbolic link.")
        root = args.folder.resolve(strict=True)
        if not root.is_dir():
            raise ValueError("Choose a demo directory.")
        state = root / STATE_NAME
        prior = previous_names(state)
        with os.scandir(root) as entries:
            current = {e.name for e in entries
                       if e.name.lower().endswith(".md")
                       and e.is_file(follow_symlinks=False)}
        result = {
            "baseline": prior is None,
            "markdown_count": len(current),
            "new_files": [] if prior is None else sorted(current - prior),
            "state_saved": args.save,
        }
        if args.save:
            save_names(state, current)
        print(json.dumps(result, indent=2, ensure_ascii=True))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Folder check stopped: {error}\n")


if __name__ == "__main__":
    main()
