"""Reply send, no deck: one entry, written verbatim for the blind judge."""

import os

ENTRY = 'SUBJECT — pick one:\n1. {{firstName}}, {{trigger}} at {{company}}?\n2. {{peer}} cut {{pain}} by {{number}}\n3. {{outcome}} without {{trade-off}}\n4. Worth 2 minutes, {{firstName}}?\n\nHi {{firstName}},\n\nSaw {{trigger}} at {{company}}. That usually means {{pain}} quietly eats {{time/money}} before anyone owns it.\n\nWe help {{team}} get {{outcome}} without {{trade-off}} — {{mechanism, 5 words}}. {{Peer}} did it in {{timeframe}}; setup took {{effort}}.\n\nReply "send" and I\'ll share the 2-minute breakdown for {{company}}. No call, no deck.\n\n— {{yourName}}\n\nFOLLOW-UP (day 3): Bumping once. Bad timing? Reply "later" and I\'ll check back next quarter. Not a fit? Say "no" and I\'ll close the loop. Either answer helps.'

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
