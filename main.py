"""Entry program for make.fun competition
u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.

Writes one short plan (at most 900 characters) to /output/entry.txt:
how someone makes $1,000 in the first week with an AI agent.
Deterministic: the same text is written on every run.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Day 1: pick one niche - mortgage brokers in one city. Your agent builds "
    "a free sample: 25 verified broker emails with names, firms and phones. "
    "Start-up cost: $0 - free agent tier, Gmail, "
    "Sheets, free Stripe account.\n"
    "\n"
    "Days 2-3: the agent sends 40 short, personal emails a day offering the "
    "sample - 80 total. Expect about 8 replies and 2 buyers; keep sending "
    "all week, about 200 emails in all, to land 5 buyers.\n"
    "\n"
    "You sell 500 verified leads plus a 3-email follow-up sequence the agent "
    "writes: $220 an order, paid in full up front by Stripe payment link. "
    "Each order takes the agent under a day to build.\n"
    "\n"
    "Days 4-7: deliver 5 orders. Math: 5 x $220 = $1,100, less Stripe fees "
    "(about $7 an order) = about $1,065 in your account by day 7. Replies "
    "low? Widen to realtors in the same city - same list, same price.\n"
    "\n"
    "First step today: give your agent the city and niche and get the "
    "25-lead sample built."
)


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
