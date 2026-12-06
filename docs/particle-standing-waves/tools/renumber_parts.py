# renumber_parts.py: a one-time edit of ..\parts\ (6 December 2026). Section 3 was first written
# with seven points; it now follows the specification's own numbering (3.1 to 3.5, with 3.1 (i) to
# (viii)), which other documents already cite. This program moves every cross-reference and every
# row label of Section 5 to that numbering. Each old text must be found exactly once.
# Run: python -I -B -X utf8 renumber_parts.py
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(os.path.dirname(HERE), "parts")

EDITS = {
    "p08_s5.html": [
        ('<tr><td>5.1, 5.2, 5.4, 5.5</td><td>c1 <code>WholeAcrossSpaces', '<tr><td>5.1, 5.3, 5.4</td><td>c1 <code>WholeAcrossSpaces'),
        ('<tr><td>5.1, 5.3</td><td><code>Decay.Complete</code>', '<tr><td>5.1, 5.2</td><td><code>Decay.Complete</code>'),
        ('<tr><td>5.2</td><td>c2 <code>restriction_rate', '<tr><td>5.1</td><td>c2 <code>restriction_rate'),
        ('<tr><td>5.2</td><td><code>same_clock_iff_fdr_integral_zero', '<tr><td>5.1</td><td><code>same_clock_iff_fdr_integral_zero'),
        ('<tr><td>5.2</td><td><code>moving_observer_reads', '<tr><td>5.1</td><td><code>moving_observer_reads'),
        ('<tr><td>5.2</td><td><code>ClockOnPlatform', '<tr><td>5.1</td><td><code>ClockOnPlatform'),
        ('<tr><td>5.3</td><td><code>wave_exists_iff_wholeTurn', '<tr><td>5.2</td><td><code>wave_exists_iff_wholeTurn'),
        ('<tr><td>5.3</td><td><code>dSpace_imp_dJoint', '<tr><td>5.2</td><td><code>dSpace_imp_dJoint'),
        ('<tr><td>5.3</td><td><code>local_on_complete', '<tr><td>5.2</td><td><code>local_on_complete'),
        ('<tr><td>5.4</td><td><code>product_image', '<tr><td>5.3</td><td><code>product_image'),
        ('<tr><td>5.4</td><td><code>common_history_subset', '<tr><td>5.3</td><td><code>common_history_subset'),
        ('<tr><td>5.4</td><td><code>whole_in_product', '<tr><td>5.3</td><td><code>whole_in_product'),
        ('<tr><td>5.4</td><td><code>parity_joint_strict', '<tr><td>5.3</td><td><code>parity_joint_strict'),
        ('<tr><td>5.5</td><td>c3 <code>whole_description_complete_iff', '<tr><td>5.4</td><td>c3 <code>whole_description_complete_iff'),
        ('<tr><td>5.5</td><td><code>factors_on_fibres', '<tr><td>5.4</td><td><code>factors_on_fibres'),
        ('<tr><td>5.6</td><td><code>build_particle', '<tr><td>5.1</td><td><code>build_particle'),
        ('<tr><td>5.6</td><td><code>Decay.one_or_several', '<tr><td>5.3</td><td><code>Decay.one_or_several'),
        ('<tr><td>5.7</td><td>none</td><td>—</td><td>—</td><td>each item of 3.7 with', '<tr><td>5.5</td><td>none</td><td>—</td><td>—</td><td>each item of 3.5 with'),
        ('if ONE-LINE, 3.2 (iv) cites Mathlib', 'if ONE-LINE, 3.1 (iii) cites Mathlib'),
        ('the name may leave and 3.5 then cites', 'the name may leave and 3.4 then cites'),
        ('GAP waits on X-g (3.4)', 'GAP waits on X-g (3.3)'),
    ],
    "p03_open.html": [
        ('(<a href="#p3-5">3.5</a>, <a href="#p3-4">3.4</a>)', '(<a href="#p3-4">3.4</a>, <a href="#p3-3">3.3</a>)'),
        ('(<a href="#p3-1">3.1</a>, <a href="#p3-2">3.2</a>, <a href="#p3-4">3.4</a>)', '(<a href="#p3-1">3.1</a>, <a href="#p3-3">3.3</a>)'),
        ('the rate of the restriction (<a href="#p3-2">3.2</a>)', 'the rate of the restriction (<a href="#p3-1-iii">3.1 (iii)</a>)'),
        ('at R := R<sub>W</sub> (<a href="#p3-5">3.5</a>)', 'at R := R<sub>W</sub> (<a href="#p3-4">3.4</a>)'),
        ('(c1, <a href="#p3-1">3.1</a> to <a href="#p3-4">3.4</a>)', '(c1, <a href="#p3-1">3.1</a> and <a href="#p3-3">3.3</a>)'),
        ('What "completely" means (<a href="#p3-5">3.5</a>)', 'What "completely" means (<a href="#p3-4">3.4</a>)'),
        ('its restriction to each space (<a href="#p3-2">3.2</a>)', 'its restriction to each space (<a href="#p3-1-ii">3.1 (ii)</a>)'),
        ('(<a href="#p3-4">3.4</a>; <code>pattern-overview</code> c1)', '(<a href="#p3-3">3.3</a>; <code>pattern-overview</code> c1)'),
        ('as on a product (<a href="#p3-4">3.4</a>)', 'as on a product (<a href="#p3-3">3.3</a>)'),
        ('its restrictions (<a href="#p3-4">3.4</a>)', 'its restrictions (<a href="#p3-3">3.3</a>)'),
        ('for a whole in motion f/γ (<a href="#p3-2">3.2</a>)', 'for a whole in motion f/γ (<a href="#p3-1-ii">3.1 (ii)</a>)'),
    ],
    "p04_s1.html": [
        ('(GEO-X-11, <a href="#p3-2">3.2</a>)', '(GEO-X-11, <a href="#p3-1-ii">3.1 (ii)</a>)'),
        ('every tile is to be read through it (<a href="#p3-5">3.5</a>)', 'every tile is to be read through it (<a href="#p3-4">3.4</a>)'),
        ('(<a href="#p3-4">3.4</a>) and on one definition of a whole (<a href="#p3-1">3.1</a> (iv))', '(<a href="#p3-3">3.3</a>) and on one definition of a whole (<a href="#p3-1-viii">3.1 (viii)</a>)'),
    ],
    "p09_s6.html": [
        ('for all preparations (<a href="#p3-5">3.5</a>)', 'for all preparations (<a href="#p3-4">3.4</a>)'),
    ],
}


def main():
    for name, edits in EDITS.items():
        path = os.path.join(PARTS, name)
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        for old, new in edits:
            n = text.count(old)
            if n != 1:
                raise SystemExit("%s: found %d times: %s" % (name, n, old))
            text = text.replace(old, new)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        print(name, len(edits), "edits")


if __name__ == "__main__":
    main()
