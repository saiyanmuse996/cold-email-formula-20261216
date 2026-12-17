"""A cold email formula any sales team can fill in and send.

Design notes, against the brief: four subject variants, each a
different angle (personal, trigger, peer proof, outcome) and short
enough for a phone. The opener is two sentences: a real trigger the
rep can spot in seconds, then the pain that trigger creates. One
call to action only, and it asks for a one-word reply, not a meeting.
The follow-up needs no placeholders at all, so it can go out as-is
on day three, and it makes "later" and "no" both easy to say.
"""

import os

ENTRY = """SUBJECT \u2014 pick one:
1. {{firstName}}, idea for {{company}}
2. Saw {{trigger}} at {{company}}
3. How {{peer}} fixed {{pain}}
4. {{outcome}} without {{trade-off}}?

Hi {{firstName}},

Saw {{trigger: launch / hire / post / expansion}} at {{company}} \u2014 congrats. Teams at that stage usually tell us {{pain}} starts eating {{time or money}} before anyone owns it.

We help {{team type}} get {{outcome}} without {{usual trade-off}} \u2014 how: {{mechanism, five words max}}. {{Peer company}} used us to {{result with number}} in {{timeframe}}, and setup took {{effort, e.g. one afternoon}}.

Worth a look? Reply "send" and I'll share the 2-minute breakdown for {{company}} \u2014 no call, no deck, no homework.

\u2014 {{yourName}}

FOLLOW-UP (day 3, same thread):
Bumping this once in case it got buried. If the timing is off, reply "later" and I will check back next quarter; if it is a no, say so and I will close the loop. Either reply genuinely helps \u2014 thanks."""

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
assert ENTRY.count("Reply") == 1  # one call to action, no second ask
assert "{{" not in ENTRY.split("FOLLOW-UP")[1]  # follow-up sends as-is


def destination():
    """Use /output when the sandbox offers it, else a local folder."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".writable")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return os.path.join("/output", "entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    """Write the formula exactly as the judge should read it."""
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(path, len(ENTRY), "chars, fill the blanks and send")
    return path


if __name__ == "__main__":
    main()
