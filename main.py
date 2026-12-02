"""Cutest Kitten Picture Showdown entry.

Writes the AI-generated kitten picture shipped next to this file to
/output/entry.png, where the judge reads it. Standard library only,
no network, nothing read from outside this repository.
"""

import os
import shutil

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kitten.png")
TARGET = "/output/entry.png"


def main():
    if not os.path.isfile(SOURCE):
        raise FileNotFoundError("kitten picture missing next to main.py: " + SOURCE)
    target_dir = os.path.dirname(TARGET)
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print("wrote", TARGET, os.path.getsize(TARGET), "bytes")


if __name__ == "__main__":
    main()
