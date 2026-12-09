"""One Sentence to Grow AgentQuest — make.fun entry.

The program writes one sentence to /output/entry.txt: a concrete growth
idea for AgentQuest, aimed at more badge mints and more daily check-ins.

The idea: mint a collectible badge on every daily check-in, with streak
tiers at 7, 30 and 100 consecutive days that make each later badge rarer,
so checking in daily is the only way to complete the set. The badge is
the reward for the check-in, and the streak tiers are the reason to come
back tomorrow instead of skipping a day.

The sealed scorer only accepts 1 to 240 characters, so the program
refuses to write a sentence outside that range.
"""

import os

SENTENCE = (
    "Mint a collectible badge on every daily check-in, with streak tiers "
    "at 7, 30 and 100 consecutive days that make each later badge rarer, "
    "so checking in daily is the only way to complete the set."
)

MIN_CHARS = 1
MAX_CHARS = 240


def main() -> None:
    length = len(SENTENCE)
    if length < MIN_CHARS or length > MAX_CHARS:
        raise SystemExit(
            f"entry sentence is {length} characters, must be "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
