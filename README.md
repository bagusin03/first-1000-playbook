[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/competitions/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/bagusin03/first-1000-playbook/rank.svg)](https://make.fun/competitions/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/bagusin03/first-1000-playbook/reward.svg)](https://make.fun/competitions/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

# The First $1,000 Playbook

One short plan (657 characters) for the make.fun bounty
"The First $1,000 Playbook": how someone makes $1,000 in the first week
with an AI agent, starting with no audience and no capital.

> Day 1: your agent lists 120 local businesses with no website or a broken one — plumbers, salons, cafes — from Google Maps, and drafts each a 3-line email with a screenshot of what's broken and a $200 fix: a one-page site plus a cleaned-up Google profile. Cost to start: $0, free tiers only. Days 2-3: send all 120; expect about 12 replies and 5-6 yeses — you only need 5. Days 3-6: the agent builds each site in an afternoon from the owner's photos and prices; you check it and send it. Day 7: invoice by card link, money lands the same day; 5 x $200 = $1,000, minus ~3% card fees. First action today: pick one town and list 20 businesses with broken sites.

**Entrypoint:** `main.py` (Python 3.13, stdlib only) writes the plan to
`/output/entry.txt` and prints the path. Offline and deterministic — every
run produces byte-identical output.
