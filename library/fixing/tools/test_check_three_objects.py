"""test_check_three_objects.py: the cases of check_three_objects.py, on a toy file about a kitchen table.

    python -I -B -X utf8 test_check_three_objects.py

Nothing of the author's theory is used here. Each case changes one thing in a file that passes and names the codes
that must then be refused (and, for the first case, the warnings that must appear).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_three_objects as C  # noqa: E402

TOTALS = ("Totals: numbers 9; fixed and tested 1; fixed on file, not re-checked 1; given by the mathematics 1; "
          "set by the definition of the units 1; set by a premise 1; a definition 1; free by result 1; not fixed 1; "
          "not stated on file 0; files disagree 1")

GOOD = """# A toy reference file: the kitchen table

""" + TOTALS + """

Complete: no

## The table

### TAB-001: the length of the long side

- What: the distance between the two short edges, along the top.
- State: FIXED AND TESTED
- Value: 1.8034
- Uncertainty: 0.0005
- Unit: m
- Fixed by: OBS-001
- Tested by: OBS-002
- Test result: the second tape gives 1.8031, inside the two uncertainties added.

### TAB-002: the number of legs

- What: how many legs carry the top.
- State: GIVEN BY THE MATHEMATICS
- Value: 4
- Derived in: the drawing, sheet 2: one leg at each corner of a rectangle.

### TAB-003: the height

- What: the distance from the floor to the top.
- State: FIXED ON FILE, NOT RE-CHECKED
- Value: 0.742
- Uncertainty: 0.001
- Unit: m
- Fixed by: OBS-003, which is THROUGH A MODEL (the maker's sheet).

### TAB-004: the mass of the top

- What: what a balance reads for the top alone.
- State: NOT FIXED
- Would be fixed by: one reading of a balance with the legs taken off.

### TAB-005: the kind of wood

- What: the species of the boards.
- State: FILES DISAGREE
- The files say: the invoice says oak; the maker's sheet says ash.

### TAB-006: the length of one inch

- What: the inch in which the maker's sheet gives its sizes.
- State: SET BY THE DEFINITION OF THE UNITS
- Value: 0.0254
- Unit: m
- Defined in: the definition of the inch, exact.

### TAB-007: the number of sides of the top

- What: how many edges the top has.
- State: SET BY A PREMISE
- Value: 4
- Premise: "the top is a rectangle", the first line of the drawing.

### TAB-008: which way the table faces

- What: the direction of the long side in the room.
- State: FREE BY RESULT
- Shown in: the drawing, sheet 1: no size of the table changes when it is turned.

### TAB-009: what "the top" names

- What: the flat board that the legs carry.
- State: A DEFINITION
- Defined in: the drawing, sheet 1, first note.

## The observations

### OBS-001: first tape reading of the long side

- What was observed: the tape's mark at the far edge, with its zero at the near edge.
- Value: 1.8034
- Uncertainty: 0.0005
- Unit: m
- Source: the notebook, page 3.
- Quote: "long side 1.8034"
- Read: full text
- Kind: RAW

### OBS-002: second tape reading of the long side

- What was observed: the same, with a second tape.
- Value: 1.8031
- Uncertainty: 0.0005
- Unit: m
- Source: the notebook, page 4.
- Quote: "long side again 1.8031"
- Read: full text
- Kind: RAW

### OBS-003: the height on the maker's sheet

- What was observed: the height printed on the maker's sheet.
- Value: 0.742
- Uncertainty: 0.001
- Unit: m
- Source: the maker's sheet.
- Quote: "height 742 mm"
- Read: abstract only
- Kind: THROUGH A MODEL: the maker's drawing
"""


def codes(text):
    r = C.check(text)
    return sorted(set(c for c, _, _ in r["failures"])), sorted(set(c for c, _, _ in r["warnings"]))


def swap(old, new):
    assert GOOD.count(old) == 1, (old[:40], GOOD.count(old))
    return GOOD.replace(old, new)


CASES = [
    ("K01 the good file passes, with its two warnings", GOOD, [], ["V01", "V02"]),
    ("K02 a name used twice", swap("### TAB-002:", "### TAB-001:"), ["T01"], None),
    ("K03 a level-3 heading that is no entry name", swap("### TAB-004: the mass", "### The mass"), ["T01", "T07"], None),
    ("K04 a fixed number with no value", swap("- Value: 1.8034\n- Uncertainty: 0.0005\n- Unit: m\n- Fixed by: OBS-001", "- Value: none\n- Uncertainty: 0.0005\n- Unit: m\n- Fixed by: OBS-001"), ["T02"], None),
    ("K05 a fixed number with no uncertainty", swap("- Uncertainty: 0.0005\n- Unit: m\n- Fixed by: OBS-001", "- Unit: m\n- Fixed by: OBS-001"), ["T02"], None),
    ("K06 a state that is not one of the nine", swap("- State: NOT FIXED", "- State: OPEN"), ["T03", "T07"], None),
    ("K07 fixed by an observation that is not in the file", swap("- Fixed by: OBS-001", "- Fixed by: OBS-009"), ["T04"], None),
    ("K08 fixed by no observation at all", swap("- Fixed by: OBS-001", "- Fixed by: the carpenter said so"), ["T04"], None),
    ("K09 tested by the observation that fixes it", swap("- Tested by: OBS-002", "- Tested by: OBS-001"), ["T05"], None),
    ("K10 fixed and tested with no test result", swap("- Test result: the second tape gives 1.8031, inside the two uncertainties added.\n", ""), ["T02"], None),
    ("K11 not fixed, and nothing said on what would fix it", swap("- Would be fixed by: one reading of a balance with the legs taken off.\n", ""), ["T02"], None),
    ("K12 the files disagree, and what they say is missing", swap("- The files say: the invoice says oak; the maker's sheet says ash.\n", ""), ["T02"], None),
    ("K13 an observation with no quotation", swap("- Quote: \"long side 1.8034\"\n", ""), ["T06"], None),
    ("K14 an observation read in a way that is not allowed", swap("- Read: abstract only", "- Read: skimmed"), ["T06"], None),
    ("K15 a model that is not named", swap("- Kind: THROUGH A MODEL: the maker's drawing", "- Kind: THROUGH A MODEL"), ["T06"], None),
    ("K16 the totals do not agree with the entries", swap("not fixed 1;", "not fixed 0;"), ["T07"], None),
    ("K17 no line of totals", swap("Totals: numbers 9;", "In all 9;"), ["T07"], None),
    ("K18 complete: yes while numbers are not fixed", swap("Complete: no", "Complete: yes"), ["T08"], None),
    ("K19 no line Complete", swap("Complete: no\n", ""), ["T08"], None),
    ("K20 fixed through a model without saying so", swap("- Fixed by: OBS-003, which is THROUGH A MODEL (the maker's sheet).", "- Fixed by: OBS-003"), ["T09"], None),
    ("K21 given by the mathematics with no place where it is derived", swap("- Derived in: the drawing, sheet 2: one leg at each corner of a rectangle.\n", ""), ["T02"], None),
    ("K22 a label's text may run over two lines", swap("- Would be fixed by: one reading of a balance with the legs taken off.", "- Would be fixed by:\n  one reading of a balance with the legs taken off."), [], None),
    ("K24 fixed and tested on an observation not read at full text", swap("- Quote: \"long side again 1.8031\"\n- Read: full text", "- Quote: \"long side again 1.8031\"\n- Read: named only"), ["T10"], None),
    ("K25 a unit's defining value with no place where it is defined", swap("- Defined in: the definition of the inch, exact.\n", ""), ["T02"], None),
    ("K26 set by a premise that is not named", swap("- Premise: \"the top is a rectangle\", the first line of the drawing.\n", ""), ["T02"], None),
    ("K27 free by result with no place where that is shown", swap("- Shown in: the drawing, sheet 1: no size of the table changes when it is turned.\n", ""), ["T02"], None),
    ("K28 a definition with no place where it is defined", swap("- Defined in: the drawing, sheet 1, first note.\n", ""), ["T02"], None),
    ("K29 a derivation that rests on something labelled UNTRACED passes with a warning",
     swap("- Derived in: the drawing, sheet 2: one leg at each corner of a rectangle.",
          "- Derived in: the drawing, sheet 2, on the corner premise (UNTRACED)."), [], ["V01", "V02", "V03"]),
]


def main():
    bad = 0
    for name, text, want_f, want_w in CASES:
        got_f, got_w = codes(text)
        ok = got_f == sorted(want_f) and (want_w is None or got_w == sorted(want_w))
        if not ok:
            bad += 1
        print("%s  %s   refused %s%s" % ("pass" if ok else "FAIL", name, got_f,
                                           "" if ok else "   wanted %s %s" % (sorted(want_f), want_w)))
    # K23: a file in which no number is left in a state that is not done may say "Complete: yes"
    done = GOOD
    for old, new in (
            ("- State: FIXED ON FILE, NOT RE-CHECKED\n- Value: 0.742\n- Uncertainty: 0.001\n- Unit: m\n- Fixed by: OBS-003, which is THROUGH A MODEL (the maker's sheet).",
             "- State: FIXED AND TESTED\n- Value: 0.742\n- Uncertainty: 0.001\n- Unit: m\n- Fixed by: OBS-001\n- Tested by: OBS-002\n- Test result: a made-up line for this case."),
            ("- State: NOT FIXED\n- Would be fixed by: one reading of a balance with the legs taken off.",
             "- State: GIVEN BY THE MATHEMATICS\n- Value: 12\n- Derived in: a made-up line for this case."),
            ("- State: FILES DISAGREE\n- The files say: the invoice says oak; the maker's sheet says ash.",
             "- State: GIVEN BY THE MATHEMATICS\n- Value: oak\n- Derived in: a made-up line for this case."),
            ("Complete: no", "Complete: yes")):
        if done.count(old) != 1:
            print("FAIL  K23 could not build the complete file (%r found %d times)" % (old[:30], done.count(old)))
            bad += 1
        done = done.replace(old, new)
    done = done.replace(TOTALS, C.check(done)["totals_line"])
    got_f, got_w = codes(done)
    ok = got_f == []
    bad += 0 if ok else 1
    print("%s  K23 a file with no number left undone may say Complete: yes   refused %s" % ("pass" if ok else "FAIL", got_f))
    # K30: the same complete file, with one derivation resting on something labelled IMPORT, may not say yes
    old = "- Derived in: the drawing, sheet 2: one leg at each corner of a rectangle."
    weak = done.replace(old, "- Derived in: the maker's sheet (IMPORT).") if done.count(old) == 1 else ""
    got_f, got_w = codes(weak)
    ok = got_f == ["T08"]
    bad += 0 if ok else 1
    print("%s  K30 Complete: yes is refused while a derivation rests on something labelled IMPORT   refused %s"
          % ("pass" if ok else "FAIL", got_f))
    total = len(CASES) + 2
    print("%d of %d pass" % (total - bad, total))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
