"""One Sentence to Grow AgentQuest.

Writes a single growth idea to /output/entry.txt. The idea turns every
public profile badge into a recruiting surface: a visitor starts a
check-in streak from the badge, mints it after three daily check-ins,
and the owner's copy upgrades, so owners share their profiles and
newcomers keep returning until they mint.
"""

from pathlib import Path

SENTENCE = (
    "Turn each public AgentQuest profile badge into a one-click invite: "
    "a visitor who checks in three days in a row mints that badge while "
    "the owner's copy upgrades, so owners share profiles and newcomers "
    "return daily to mint."
)


def check(sentence: str) -> None:
    """Fail loudly if the entry would miss the 1-240 character gate."""
    if not 1 <= len(sentence) <= 240:
        raise ValueError(f"entry is {len(sentence)} characters, gate is 1-240")
    if not sentence.strip():
        raise ValueError("entry is only white space")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    check(SENTENCE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
