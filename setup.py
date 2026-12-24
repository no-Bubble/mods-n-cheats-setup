#!/usr/bin/env python3
"""Mods n' Cheats workspace installer.

Reads CONTENTS.md (next to this script or in the current folder) and writes
every file it holds into the current working folder as plain text.

What this script does, and nothing else:
- opens CONTENTS.md and splits it into file blocks at the @@@FILE markers
- creates the needed folders and writes the 5 text files
- prints one WROTE line per file, then SETUP DONE
It uses no network, starts no other program and deletes nothing.
"""
import os
import sys


def read_contents():
    here = os.path.dirname(os.path.abspath(__file__))
    for path in (os.path.join(here, "CONTENTS.md"),
                 os.path.join(os.getcwd(), "CONTENTS.md")):
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8", newline="") as f:
                return f.read()
    raise SystemExit("FAILED: CONTENTS.md not found next to setup.py or in the current folder")


def parse(text):
    files = []
    pos = 0
    while True:
        i = text.find("@@@FILE ", pos)
        if i < 0:
            break
        if i > 0 and text[i - 1] != "\n":
            pos = i + 1
            continue
        j = text.find("\n", i)
        if j < 0:
            raise SystemExit("FAILED: bad @@@FILE line")
        rel = text[i + len("@@@FILE "):j].strip()
        start = j + 1
        end_mark = "@@@END " + rel + "\n"
        k = text.find(end_mark, start)
        if k < 0 and text.endswith("@@@END " + rel):
            k = len(text) - len("@@@END " + rel)
            body = text[start:k]
            files.append((rel, body))
            break
        if k < 0:
            raise SystemExit("FAILED: block not closed: " + rel)
        files.append((rel, text[start:k]))
        pos = k + len(end_mark)
    return files


def main():
    files = parse(read_contents())
    if len(files) < 5:
        raise SystemExit("FAILED: too few files in CONTENTS.md (" + str(len(files)) + ")")
    cwd = os.getcwd()
    for rel, body in files:
        if not body.strip():
            raise SystemExit("FAILED: empty file block: " + rel)
        dst = os.path.join(cwd, *rel.split("/"))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, "w", encoding="utf-8", newline="") as f:
            f.write(body)
        print("WROTE " + rel + " (" + str(len(body.encode("utf-8"))) + " bytes)")
    print("SETUP DONE (" + str(len(files)) + " files)")
    print("Next: run /close to start a new chat and send !new <your game name>")


if __name__ == "__main__":
    main()
