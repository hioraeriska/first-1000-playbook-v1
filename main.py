#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes one short plan (532 characters) to /output/entry.txt: a
numbered plan for making $1,000 in the first week with an AI agent
by fixing Google profiles for restaurants. Concrete steps with
numbers: what the agent does, who pays, what it costs, and the
arithmetic to $1,000 in seven days.
"""

import os

PLAN = "Restaurants, in numbered steps. 1. Ask the agent to list 50 restaurants near you with no menu, no photos, and under 20 reviews on Google. 2. It emails each owner offering a fixed-up profile — menu, 10 photos, review replies — for $210, done in 48 hours. 3. It does the work for the five who say yes and sends a Stripe link with each. 4. The owner pays before the profile goes live. The maths: 50 emails, 10 replies, 5 pay $210 = $1,050, Stripe takes about $32, you keep $1,018 in seven days. It costs $0 to start. Do step 1 tonight."

def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

def main():
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(PLAN)

if __name__ == "__main__":
    main()
