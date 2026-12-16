"""Check the supplied-payload scenario against two synthetic MCP payloads."""
import argparse
from copy import deepcopy
import json
from pathlib import Path


def check_edit(before, after, key, locale, value):
    expected = deepcopy(before["localizations"])
    if locale not in expected[key] or expected[key][locale] == value:
        raise ValueError("Choose an existing locale and a different translation")
    expected[key][locale] = value
    if after.get("localizations") != expected:
        raise ValueError("Unexpected translation changes or missing entries")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("key")
    parser.add_argument("locale")
    parser.add_argument("value")
    args = parser.parse_args()
    check_edit(json.loads(args.before.read_text()), json.loads(args.after.read_text()),
               args.key, args.locale, args.value)
