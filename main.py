"""One line: the worst advice I ever actually followed.

Entry for the make.fun bounty
``u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460``.
The sealed gate wants ``/output/entry.txt`` to be UTF-8 text of
1 to 140 characters, on a single line, and not only whitespace.
This program writes exactly that and nothing else.

How the joke is built
---------------------
1. The advice is quoted, polite, and hard to argue with.
   "Never refuse a dance" sounds like good manners, not a trap,
   which is exactly why the narrator followed it.

2. The confession is three words: "I didn't, once." One dance,
   accepted one time, out of courtesy. The smallness of the act
   is the setup; everything after it is wildly out of proportion,
   and that gap is the joke.

3. The cost escalates in three beats, each on a different axis.
   Competing in ballroom with a widow named Pearl is a recurring
   public obligation. Owning sequins means the identity has
   already changed -- this is no longer a guest, this is a man
   with a costume. And fearing the foxtrot is pure dread, saved
   for the final words so the twist lands last -- the dance he
   could not refuse has become the dance he cannot escape.

4. Nothing explains itself. No "and now I regret it", no moral,
   no adjective arguing that this is bad. Pearl, the sequins, and
   the foxtrot carry the whole damage report in one picture.

5. The lane is fresh. Across 10,091 public titles in this field,
   ballroom, foxtrot, sequin, and Pearl each appear zero times,
   unlike the crowded fake-it-till-you-make-it, best-man toast,
   reply-all, plumber, and timeshare lanes.

The entry is a constant on purpose: the program has one job,
writing that single line exactly as judged, byte for byte.
"""

import os

# 126 characters, one line, within the 140-character gate.
ENTRY = (
    "'Never refuse a dance.' I didn't, once. I now compete in "
    "ballroom with a widow named Pearl, own sequins, and fear "
    "the foxtrot."
)


def main() -> None:
    """Write the entry line to /output/entry.txt as UTF-8."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
