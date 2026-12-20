"""Check that the Census API key is not in any file or commit in this repo.

Prints file names and commit IDs only, never the key.
Run from anywhere: .venv/Scripts/python workshop-03/pulls/check_key.py
Exit code: 0 = key not found, 1 = key found or the check could not run.
"""

import os
import subprocess
import sys
from pathlib import Path

from dotenv import load_dotenv

REPO = Path(__file__).resolve().parents[2]


def git(*args, stdin=None):
    # The key is never passed to Git, so it cannot show up in a command.
    result = subprocess.run(
        ["git", *args], cwd=REPO, input=stdin, capture_output=True
    )
    if result.returncode != 0:
        sys.exit(f"Check failed: git {args[0]} returned an error")
    return result.stdout


def read_objects(ids):
    """Yield (id, content) for each Git object."""
    ids = list(ids)
    if not ids:
        return
    data = git("cat-file", "--batch", stdin="\n".join(ids).encode() + b"\n")
    position = 0
    for object_id in ids:
        end = data.index(b"\n", position)
        header = data[position:end].split()
        if len(header) != 3:
            sys.exit(f"Check failed: could not read Git object {object_id}")
        size = int(header[2])
        yield object_id, data[end + 1 : end + 1 + size]
        position = end + 1 + size + 1


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    load_dotenv(REPO / ".env")
    key = os.environ.get("CENSUS_API_KEY", "").strip()
    if not key:
        sys.exit("CENSUS_API_KEY is missing from .env")
    needle = key.encode()

    def show(path):
        return os.fsdecode(path).replace(key, "[KEY]")

    found = False

    # 1. Files Git would commit: tracked, plus untracked and not ignored.
    listing = git("ls-files", "-z", "--cached", "--others", "--exclude-standard")
    paths = sorted(set(listing.split(b"\0")) - {b""})
    checked = 0
    for path in paths:
        full = REPO / os.fsdecode(path)
        if not full.is_file():
            continue  # deleted from disk; any staged copy is checked below
        checked += 1
        if needle in full.read_bytes() or needle in path:
            found = True
            print(f"KEY FOUND in file: {show(path)}")

    # 2. Staged copies, which can differ from the file on disk.
    staged = {}
    for entry in git("ls-files", "-s", "-z").split(b"\0"):
        if entry:
            info, path = entry.split(b"\t", 1)
            mode, blob, _ = info.decode().split()
            if mode != "160000":  # skip submodule links
                staged.setdefault(blob, set()).add(path)
    for blob, content in read_objects(staged):
        if needle in content:
            found = True
            for path in sorted(staged[blob]):
                print(f"KEY FOUND in staged copy: {show(path)}")

    # 3. Full history: every commit on every branch and tag, plus commits
    #    still in the reflog. Covers file contents, names, and messages.
    if git("rev-parse", "--is-shallow-repository").strip() == b"true":
        sys.exit("Check failed: this copy of the repo lacks its full history")
    commits = git("rev-list", "--all", "--reflog").decode().split()
    history = {}
    for commit in commits:
        for entry in git("ls-tree", "-r", "-z", commit).split(b"\0"):
            if entry:
                info, path = entry.split(b"\t", 1)
                _, kind, blob = info.decode().split()
                if needle in path:
                    found = True
                    print(f"KEY FOUND in a file name in commit {commit}: {show(path)}")
                if kind == "blob":
                    history.setdefault(blob, []).append((commit, path))
    for commit, content in read_objects(commits):
        if needle in content:
            found = True
            print(f"KEY FOUND in the message or details of commit {commit}")
    for blob, content in read_objects(history):
        if needle in content:
            found = True
            for commit, path in history[blob]:
                print(f"KEY FOUND in commit {commit}: {show(path)}")

    print(f"Checked {checked} files and {len(commits)} commits.")
    if found:
        sys.exit("Result: key FOUND. Do not push.")
    print("Result: key not found.")


if __name__ == "__main__":
    main()
