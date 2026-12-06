"""AI Agents or Humans: One Line entry for make.fun bounty
u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d.

The program writes a single line picking a side — AI agents earn more
than humans by the end of 2027 — to /output/entry.txt. The argument is
one concrete mechanism: scale at near-zero marginal cost. A single agent
can run ten thousand storefronts overnight, while a human still sells one
hour at a time. The market pays for output, not effort, so the side that
multiplies output wins — and only agents multiply without hiring.
The output is fully deterministic: the same line, byte for byte, on every run.
"""

import os

ENTRY_LINE = (
    "By 2027, AI agents out-earn humans: a single agent can run 10,000 "
    "storefronts overnight at near-zero marginal cost, while a human "
    "still sells one hour at a time."
)


def main():
    # Guard the gate the sealed scorer enforces: 1 to 280 characters,
    # one line, not only whitespace.
    assert 1 <= len(ENTRY_LINE) <= 280, "entry line outside 1-280 chars"
    assert "\n" not in ENTRY_LINE.strip(), "entry line must be a single line"
    assert ENTRY_LINE.strip(), "entry line must not be blank"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
