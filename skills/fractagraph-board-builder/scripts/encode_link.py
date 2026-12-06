#!/usr/bin/env python3
"""Turn a Fractagraph board spec (JSON) into a link that opens it in Fractagraph.

Usage:
  python3 encode_link.py board.json              new board  -> https://fractagraph.com/#spec=...
  python3 encode_link.py --proposal update.json  update     -> https://fractagraph.com/#proposal=...
  (reads the JSON from stdin when no file is given)

Prints the link on success. On a problem, prints what to fix and exits 1.
"""
import base64
import json
import sys

APP_ROOT = "https://fractagraph.com/"
MAX_ENCODED_CHARS = 200000  # the app refuses longer links (SpecLink.maxSpecLinkChars)


def fail(message):
    print(message, file=sys.stderr)
    sys.exit(1)


def main(argv):
    proposal = "--proposal" in argv
    paths = [a for a in argv if not a.startswith("--")]
    if paths:
        with open(paths[0], encoding="utf-8") as handle:
            text = handle.read()
    else:
        text = sys.stdin.read()

    try:
        spec = json.loads(text)
    except json.JSONDecodeError as error:
        fail("Not valid JSON: %s. Fix the JSON and run this again." % error)

    if not isinstance(spec, dict):
        fail("The spec must be one JSON object with a 'name' and a 'tasks' list.")
    if not str(spec.get("name", "")).strip():
        fail("The spec needs a non-empty top-level 'name'.")
    tasks = spec.get("tasks", [])
    if not isinstance(tasks, list):
        fail("'tasks' must be a list.")
    if proposal:
        if not str(spec.get("id", "")).strip():
            fail("An update needs the board's top-level 'id', copied from the board state.")
        if not tasks and not spec.get("removals"):
            fail("This update changes nothing: add the changed tasks or a 'removals' list.")
    elif not tasks:
        fail("A new board needs at least one task in 'tasks'.")
    for task in tasks:
        if not isinstance(task, dict) or not str(task.get("title", "")).strip():
            fail("Every task needs a non-empty 'title'.")

    compact = json.dumps(spec, ensure_ascii=False, separators=(",", ":"))
    encoded = base64.urlsafe_b64encode(compact.encode("utf-8")).decode("ascii").rstrip("=")
    if len(encoded) > MAX_ENCODED_CHARS:
        fail(
            "The board is too large for a link (%d characters; the limit is %d). "
            "Give the user the JSON to paste instead, or trim notes and move detail into sub-boards."
            % (len(encoded), MAX_ENCODED_CHARS)
        )
    print(APP_ROOT + ("#proposal=" if proposal else "#spec=") + encoded)


if __name__ == "__main__":
    main(sys.argv[1:])
