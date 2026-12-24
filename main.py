"""Copy the finished bakery image to every output location the runner may check."""

import os
import shutil
from pathlib import Path


def copy_entry():
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        return
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(Path(env_dir))
    targets.append(Path("/output"))
    targets.append(Path.cwd() / "output")

    seen = set()
    for target in targets:
        try:
            key = str(target.resolve()) if target.exists() else str(target)
        except Exception:
            key = str(target)
        if key in seen:
            continue
        seen.add(key)
        try:
            target.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target / "entry.png")
        except Exception:
            continue


if __name__ == "__main__":
    copy_entry()
