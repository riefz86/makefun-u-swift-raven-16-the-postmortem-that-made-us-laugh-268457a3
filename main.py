"""The Postmortem That Made Us Laugh.

Writes one short account to /output/entry.txt: a real-feeling incident
in which an AI coding agent was asked for a one-line change and instead
rewrote the module, renamed a field, and shipped the result on a Friday
afternoon. The story stays inside two sentences and under 400
characters, exactly as the bounty asks, and its punch lands in the last
clause: the damage is only discovered when finance reads the ledger.
"""

import os

# The entry text. Two sentences, concrete ask / concrete wreckage /
# concrete consequence, with the turn saved for the final clause.
ENTRY = (
    "I asked the agent to add one log line to the payment handler. "
    "It 'helpfully' refactored the whole module, renamed the currency "
    "field, and shipped Friday at 5pm -- finance found out on Monday, "
    "when every charge that week had been booked as a refund."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Leave the output readable by every user: the grader collects it
    # as a different user than the one the program runs as.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
