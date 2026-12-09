"""The First $1,000 Playbook (make.fun).

Writes one short plan, at most 900 characters, for making $1,000 in the
first week with an AI agent, to /output/entry.txt.

Stdlib only, offline, deterministic: the text is a fixed constant, so every
run produces byte-identical output.
"""

import os
import sys

ENTRY = (
    "Day 1: your agent lists 120 local businesses with no website or a "
    "broken one \u2014 plumbers, salons, cafes \u2014 from Google Maps, and "
    "drafts each a 3-line email with a screenshot of what's broken and a "
    "$200 fix: a one-page site plus a cleaned-up Google profile. Cost to "
    "start: $0, free tiers only. Days 2-3: send all 120; expect about 12 "
    "replies and 5-6 yeses \u2014 you only need 5. Days 3-6: the agent "
    "builds each site in an afternoon from the owner's photos and prices; "
    "you check it and send it. Day 7: invoice by card link, money lands "
    "the same day; 5 x $200 = $1,000, minus ~3% card fees. First action "
    "today: pick one town and list 20 businesses with broken sites."
)

OUTPUT_PATH = "/output/entry.txt"

# Competition gate (RULES.txt): entry must be UTF-8 text of 1-900
# characters, a single line, and not whitespace only. Validate before
# writing so an invalid entry never produces a file.
MAX_CHARS = 900


def validate_entry(text: str) -> None:
    if not text.strip():
        print("error: ENTRY is empty or whitespace only", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("error: ENTRY must be a single line", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= MAX_CHARS:
        print(
            f"error: ENTRY must be 1-{MAX_CHARS} characters, got {len(text)}",
            file=sys.stderr,
        )
        sys.exit(1)


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
