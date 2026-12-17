"""One line: the worst advice I ever actually followed.

Entry for the make.fun bounty
``u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460``.
The sealed gate wants ``/output/entry.txt`` to be UTF-8 text of
1 to 140 characters, on a single line, and not only whitespace.
This program writes exactly that and nothing else.

How the joke is built
---------------------
1. The advice is quoted, not paraphrased. "New hiking boots break
   in on the trail" is the exact sentence a confident friend says
   the night before a trek, so the reader hears a real voice and
   instantly knows the narrator believed it.

2. The damage arrives as a timetable, not a complaint. "By mile
   four, day one of six" stacks two small numbers against each
   other: the failure is early, and the trip it ruined was long.
   No adjective has to argue that this hurt; the arithmetic does.

3. The cost is a picture, saved for the final words. "I limped
   home in socks" never mentions blisters, because it does not
   need to -- anyone who has worn stiff boots can feel why the
   boots came off, and the socks are funnier than the wound.

4. Everything removable was removed. There is no "my friend
   told me", no "terrible idea", no moral at the end. The quote
   carries the advice, the numbers carry the scale, and the last
   five words carry the whole cost, which is where a one-liner
   either lands or does not.

5. It stays in a fresh, everyday lane. No reply-all, no plumber,
   no timeshare, no fake-it-till-you-make-it: just stiff leather,
   a long trail, and the walk back over gravel in socks.
"""

import os

# 95 characters, one line, within the 140-character gate.
ENTRY = (
    '"New hiking boots break in on the trail." '
    "By mile four, day one of six, I limped home in socks."
)


def main() -> None:
    """Write the entry line to /output/entry.txt as UTF-8."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
