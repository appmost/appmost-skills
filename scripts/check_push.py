#!/usr/bin/env python3
"""Check exact outgoing Git snapshots, including commits later reverted."""
import re
import subprocess
import sys
sys.dont_write_bytecode = True
from repo_checks import scan_guidance, scan_text


def git(*args):
    return subprocess.check_output(["git", "--no-replace-objects", *args])


def check_range(base, tip):
    seen = set()
    for commit in git("rev-list", tip, "^" + base).decode().splitlines():
        # Check both identities without printing contact details or matched text.
        meta = git("show", "-s", "--format=%ae%x00%ce%x00%an%n%cn%n%B", commit)
        author, committer, message = meta.decode().split("\0", 2)
        for email in (author, committer):
            if not re.fullmatch(r"(?:[\w+-]+@users\.noreply\.github\.com|noreply@github\.com)", email):
                yield commit, "use a GitHub noreply identity"
        for finding in scan_text(message):
            yield commit, finding
        for entry in git("ls-tree", "-rlz", commit).split(b"\0"):
            if not entry:
                continue
            header, path = entry.decode().split("\t", 1)
            mode, kind, oid, size = header.split()
            if mode not in ("100644", "100755") or kind != "blob" or int(size) > 512_000:
                yield commit, "unexpected file type or size"
                continue
            if scan_text(path) or any(p.startswith(".env") or p in {".build", "__pycache__"}
                                      for p in path.split("/")):
                yield commit, "private filename"
            key = (oid, path)
            if key in seen:
                continue
            seen.add(key)
            data = git("cat-file", "blob", oid)
            if b"\0" in data:
                yield commit, "binary file"
            text = data.decode()
            for finding in scan_text(text) + scan_guidance(path, text):
                yield commit, finding


def main():
    failed = False
    for line in sys.stdin:
        _, tip, ref, base = line.split()
        if not tip.strip("0"):
            continue
        if not ref.startswith("refs/heads/") or scan_text(ref):
            raise ValueError("unreviewed ref")
        if not base.strip("0"):
            base = "refs/remotes/origin/main"
        for commit, problem in check_range(base, tip):
            print(f"Blocked {commit[:12]}: {problem}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, subprocess.CalledProcessError):
        sys.exit("Unable to verify outgoing history. Check refs, encoding and local history.")
