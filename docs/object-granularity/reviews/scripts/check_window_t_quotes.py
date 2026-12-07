# -*- coding: utf-8 -*-
"""CHECK-WINDOW-T: every quotation of the author in DERIVE-WINDOW-T, section 1 and
sections 7.4, 11, read against his archived words (both archives), character for
character after one normalisation: runs of white space to one space, curly quotes
and apostrophes to straight ones. Nothing else is changed.

Run: python -I -B -X utf8 check_window_t_quotes.py
"""
import os
import re

NEW = r"GR\chris_words"
OLD = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"


def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2026", "...")
    return re.sub(r"\s+", " ", s).strip()


def files_for(msg):
    out = []
    for root in (NEW, OLD):
        for name in os.listdir(root):
            if re.match(r"msg_%s_" % msg, name) or re.match(r"msg_\d+_%s_" % msg, name):
                p = os.path.join(root, name)
                if p not in out:
                    out.append(p)
    return out


QUOTES = [
    ("1485", "This needs to be consistent with GR. So, it needs to be in the frame that moves with the particle. All values must be in units of the frame of reference that they're measured in. Reletivity taught us this, and we can't stop applying the logic when we're no longer talking about relativity."),
    ("1483", "I mean this quite literally. Granularity enforces a minium distance in m3. M1 is no difference."),
    ("1483", "But, we really need to take the distance as the square of all 4 dimensions."),
    ("1483", "Basically, if the object is moving fast, then the minimum time distance probably changes. The point is that it's a minimum distance in x,x,y and t, not x,y,z."),
    ("1473", "Yeah, and I think you'll find that it's dependent on the frame of reference. I feel like that's important."),
    ("1473", "What I mean is that relativity also effects ε the same way it effects clock, mass and scale."),
    ("1455", "I think the planks constant is useful here. This is what allows life to make choices (I think the ability to collapse things) is actually the most important ability of what makes life."),
    ("1455", "Our guiding principle here is that this part of the universe was designed very elegantly so that life can exist and have free will to make choices. We want to stay grounded in physics and math, but this is what the math seems to be telling us."),
    ("1486", "Not really, but if it follow naturally and we can write a lean proof to prove it, then we can adopt it."),
    ("1480", "It wouldn't matter how far apart they are. Like forces, this happens instantaneously."),
    ("1479", "What if it's one event? That feels to me."),
    ("1466", "We already showed that there is a minimum time. Now, imagine that two objects collapse at different intervals, but both at the minimum time from the last collapse. If the clock isn't sync'd, there would be a interval less then the minimum time. So, two particles need to have a sync'd collapse. Then, we can use the transitive argument to show that all clocks in the causual boundary share the same clock tick."),
    ("1407", "yes to both questions above"),
    ("1407", "the boundary comes out the same whichever route is taken (curvature plus f dot dr, or overlaps), and it is set by the same condition in each observer's own units; not that every observer gets the same distance (that would be the merge)"),
    ("1384", "We're still missing time. When you mention frequency, it occurs to me that we don't have a fundamental unit of time that we can express Granularity's top frequency as. My intuition here is that the fundamental frequency will be a constant, we can call it F. It will define the minimum clock tick."),
    ("1381", "So, there's a good chance that the limit of the causual boundary is where the size of mass is so small that the unvertainy in the position is the size of the observable universe. Basically, it's impossible to measure anything. This might be where planks constant comes in. Granularity is smallest at the persent, and grows in the past and future."),
    ("1377", "I want to make this a little more clear. The smallest transition. You anchored it as ε = ħ/T_H"),
    ("1377", "Objects further apart have less overlap. I think the overlap is part of planks constant, I'm just not sure how or where."),
    ("1374", "my gut feeling here is the overlap. What you can observe depends on the strength of the overlap. It feels like it's related to the product."),
    ("1368", "One of the key insights is that collapse happens over the entire causual boundary, and the causal boundary extends forwards and backwards."),
    ("317", "ε is anchored at ħ/T_H. It connects planks constant to the big bang."),
    ("316", "At that point, nothing from A's world is above the smallest transition and it can't observe anything."),
    ("316", "Hopefully, you'll find that the time it takes to not be able to observe anything is somewhat simlar to the time of the big bang, but it's fine if you don't."),
    ("151", "no the big bang isn't the start of the universe, it's the start of the observable universe."),
    ("151", "Then, it's a simple planks constant to show that we stop being able to observe particles as they become too red shifted, and a change of rulers."),
    ("139", "Planck's constant stays the same in every frame"),
    ("139", "the photon will see growing granularity until it's impossible to make a single observation."),
    ("325", "Let's add this."),
    ("325", "What does differ between observers in one frame is their own smallest transition"),
    ("325", "That is Granularity, not the scale."),
    ("1489", "I suppose both are true. It is (a), but (b) is also true."),
    ("1478", "It's not a step of B becaue B didn't do it, A did it."),
]

ok_all = True
for msg, q in QUOTES:
    fs = files_for(msg)
    hits = []
    for p in fs:
        with open(p, encoding="utf-8", errors="replace") as fh:
            txt = norm(fh.read())
        if norm(q) in txt:
            hits.append(os.path.basename(p))
    ok = bool(hits)
    ok_all = ok_all and ok
    print(f"msg_{msg}: {'FOUND' if ok else 'NOT FOUND'} in {hits if hits else [os.path.basename(p) for p in fs]} :: {q[:70]}")

print()
print("ALL FOUND" if ok_all else "SOME NOT FOUND")
