"""One line: the worst advice I ever actually followed.

Entry for the make.fun bounty
``u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460``.
The sealed gate wants ``/output/entry.txt`` to be UTF-8 text of
1 to 140 characters, on a single line, and not only whitespace.
This program writes exactly that and nothing else.

How the joke is built
---------------------
1. The advice is tiny, polite, and quoted exactly. "Always wave
   back" is the kind of thing everyone has been told and nobody
   has ever questioned, which is why following it feels safe.

2. The confession is two words: "I did, once." One wave, one
   time. The smallness of the act is the setup; everything after
   it is wildly out of proportion, and that gap is the joke.

3. The cost escalates in three beats, each on a different axis.
   A stranger's reunion every August is a recurring obligation.
   Being in the will is absurd intimacy with people whose names
   the narrator may not know. Bringing the potato salad is the
   permanent menial duty, saved for the final words.

4. Nothing explains itself. There is no "and now I regret it",
   no moral, no adjective arguing that this is bad. The calendar,
   the will, and the potato salad carry the whole damage report.

5. It stays out of the crowded lanes. No fake-it-till-you-make-it,
   no best-man toast, no reply-all, no plumber, no timeshare:
   just one polite wave and a lifetime of Augusts.

The entry is a constant on purpose: the program has one job,
writing that single line exactly as judged, byte for byte.
"""

import os

# 127 characters, one line, within the 140-character gate.
ENTRY = (
    "'Always wave back.' I did, once. I now attend a stranger's "
    "reunion every August, I'm in the will, and I bring the "
    "potato salad."
)


def main() -> None:
    """Write the entry line to /output/entry.txt as UTF-8."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
