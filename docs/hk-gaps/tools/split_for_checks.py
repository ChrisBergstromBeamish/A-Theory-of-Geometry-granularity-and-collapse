# split_for_checks.py: writes a copy of hk-gaps.html with the holders' own words (span.held) blanked, so that the
# project's check_words.py and check_numbers.py can be run on the page's own sentences alone; and a copy with only
# the holders' words, to report their hits apart. Written by BUILD-hk-gaps (build wave 8), 6 December 2026.
# The author's quotations (p.hint, marked "The author (" on their line) and the objectors' words (p.obj) stay in the
# first copy: the project's tools set the author's quotations apart themselves; the objectors' words are read by eye.
# Out: ..\reviews\BUILD-hk-gaps_work\own_only.html and held_only.html.
# Run: python -I -B -X utf8 split_for_checks.py
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
W = os.path.join(ART, "reviews", "BUILD-hk-gaps_work")

with open(os.path.join(ART, "hk-gaps.html"), encoding="utf-8") as fh:
    page = fh.read()
own = re.sub(r'(?s)<span class="held">.*?</span>', '<span class="held"> </span>', page)
held = "\n".join("<p>%s</p>" % m for m in re.findall(r'(?s)<span class="held">(.*?)</span>', page))
os.makedirs(W, exist_ok=True)
with open(os.path.join(W, "own_only.html"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write(own)
with open(os.path.join(W, "held_only.html"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("<html><body>\n" + held + "\n</body></html>\n")
print("own_only.html %d bytes; held_only.html %d bytes" % (len(own), len(held)))
