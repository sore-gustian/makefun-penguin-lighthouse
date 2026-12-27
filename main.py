#!/usr/bin/env python3
"""Write the entry image to the output directory.

The picture: a plump penguin squeezed into the lamp room of a tiny
red-and-white lighthouse, yawning hugely behind one flipper while the
other still turns the crank, keeping the big golden lamp lit so three
sleepy little boats in striped nightcaps can find their way home.
"""

import os
import shutil
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def output_dir() -> Path:
    """Arg wins, then $OUTPUT_DIR, then the harness default /output."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    destination_dir = output_dir()
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    shutil.copyfile(SOURCE, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
