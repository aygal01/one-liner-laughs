"""One-Liner Laughs — make.fun bounty entry.

Prints a single original one-line joke (at most 200 characters).
Deterministic: no randomness, no input, no network, no clock.
The grader runs it as `python3 -P -s main.py`; it prints exactly
one line to stdout and exits 0.
"""

JOKE = (
    "I asked my computer for a joke and it replied, "
    "'Error 404: humor not found' — so I wrote this one myself."
)


def main() -> None:
    # The brief caps the line at 200 characters; fail loudly if the
    # joke ever grows past the limit instead of shipping a bad entry.
    assert len(JOKE) <= 200, f"joke is {len(JOKE)} chars, limit is 200"
    assert "\n" not in JOKE, "the joke must stay on one line"
    print(JOKE)


if __name__ == "__main__":
    main()
