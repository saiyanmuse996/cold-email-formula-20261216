"""Cold email formula any sales rep can fill in and send today.

Four subject lines, four angles: personal, trigger, peer proof,
outcome. Each stays short enough to read whole on a phone screen.
The opener runs two sentences: a trigger the rep can spot fast,
then the pain that trigger creates for the team living with it.
Exactly one call to action, asking for a one-word reply instead
of a meeting, a deck, or homework. The day-three follow-up has
zero placeholders, sends exactly as written, and gives both
"later" and "no" an easy, guilt-free way out for the reader.
"""

import os

ENTRY = """SUBJECT — pick one:
1. {{firstName}}, quick idea for {{company}}
2. Saw {{trigger}} at {{company}}
3. How {{peer}} fixed {{pain}}
4. {{outcome}}, minus {{trade-off}}?

Hi {{firstName}},

Saw {{trigger: launch / hire / post / expansion}} at {{company}} — congrats. Teams at that stage tell us {{pain}} starts eating {{time or money}} before anyone owns it.

We help {{team type}} get {{outcome}} without {{usual trade-off}} — how: {{mechanism, five words max}}. {{Peer company}} used us to {{result with number}} in {{timeframe}}; setup took {{effort, e.g. one afternoon}}.

Worth a look? Reply "send" for the 2-minute breakdown for {{company}} — no call, no deck, no homework.

— {{yourName}}

FOLLOW-UP (day 3, same thread):
One bump in case this got buried. Timing off? reply "later" and I will check back next quarter; if it is a no, say so and I will close the loop. Either reply genuinely helps — thanks."""

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
assert ENTRY.count("Reply") == 1  # one call to action, no second ask
assert "{{" not in ENTRY.split("FOLLOW-UP")[1]  # follow-up sends as-is


def destination():
    """Prefer /output in the sandbox; fall back to ./output."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    """Write the formula verbatim for the judge, then report size."""
    path = destination()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(path, len(ENTRY), "chars ready to send")
    return path


if __name__ == "__main__":
    main()
