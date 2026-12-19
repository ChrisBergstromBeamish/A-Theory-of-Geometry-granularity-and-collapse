"""check_three_objects.py: refuse a reference file of constants in which a constant has no observation that
fixes it, or none that tests it, or which calls itself complete while a number is not fixed.

    python -I -B -X utf8 check_three_objects.py <reference file .md> [--quiet]

Exit 0 when nothing is refused (warnings may still be printed), exit 1 otherwise.

THE FORM OF THE FILE IT READS

An entry starts with a heading of level 3 whose first word is its name, three capital letters, a hyphen and three
digits, followed by a colon:

    ### ABC-001: the short name of the number

Under it stand lines of the form "- Label: text". A line that does not start with "- " continues the text of the
label above it. An entry ends at the next heading. Entries whose name starts with OBS are observations; every other
entry is a number, a choice or a table of one of the objects.

Labels of a number, choice or table:
    What                 always
    State                always; exactly one of
                             FIXED AND TESTED
                             FIXED ON FILE, NOT RE-CHECKED
                             GIVEN BY THE MATHEMATICS
                             SET BY THE DEFINITION OF THE UNITS
                             SET BY A PREMISE
                             A DEFINITION
                             FREE BY RESULT
                             NOT FIXED
                             NOT STATED ON FILE
                             FILES DISAGREE
    Value, Uncertainty, Unit, Fixed by     for the two FIXED states ("Uncertainty: exact" and
                                           "Unit: pure number" are allowed; "none" is not)
    Tested by, Test result                 for FIXED AND TESTED
    Value, Derived in                      for GIVEN BY THE MATHEMATICS
    Value, Unit, Defined in                for SET BY THE DEFINITION OF THE UNITS
    Value, Premise                         for SET BY A PREMISE (the premise is named, with where it stands)
    Defined in                             for A DEFINITION (it names an object and claims nothing)
    Shown in                               for FREE BY RESULT (a combination that no reading fixes, with the
                                           place where that is shown)
    Would be fixed by                      for NOT FIXED and NOT STATED ON FILE
    The files say                          for FILES DISAGREE
"Fixed by" and "Tested by" name observations of the same file by their names (OBS-...). The observation that
tests a number is never one that fixes it.

Labels of an observation:
    What was observed, Value, Uncertainty, Unit, Source, Quote
    Read      one of: full text / abstract only / compilation only / named only / from memory /
              not re-read (carried from an earlier file)
    Kind      RAW, or THROUGH A MODEL followed by the model's name

One line of the file, outside every entry, gives the totals and must agree with the entries. It starts with
"Totals: numbers N" and then gives each of the ten states in the order above, in small letters, with its
number, separated by "; ". When the line is wrong the check prints the line it expects.

One more line says whether the file is complete:

    Complete: no        (or: Complete: yes)

"Complete: yes" is refused while any number is in one of the states FIXED ON FILE, NOT RE-CHECKED; NOT FIXED;
NOT STATED ON FILE; FILES DISAGREE, and while any entry in another state rests on something that its own text
labels IMPORT or UNTRACED (the words in capitals under "Derived in", "Premise", "Defined in" or "Shown in"):
what is imported or not traced carries nothing.

WHAT IS REFUSED (each with its code)
    T01  a name used twice, or a heading of level 3 that is not an entry name
    T02  a label that the entry's state requires is missing or empty or "none"
    T03  a state that is not one of the ten
    T04  "Fixed by" or "Tested by" names no observation of the file
    T05  the observation that tests a number also fixes it
    T06  an observation with a missing label, a Read or a Kind that is not of the allowed form
    T07  the line of totals is missing or does not agree with the entries
    T08  the line "Complete:" is missing, or says yes while a number is not fixed or not re-checked
    T09  a number is fixed by an observation whose Kind is not RAW and the entry does not say so
         (its "Fixed by" text must then hold the words "THROUGH A MODEL")
    T10  a number in the state FIXED AND TESTED whose fixing or testing observation was not read at full text
WARNINGS
    V01  a number in the state FIXED ON FILE, NOT RE-CHECKED
    V02  an observation not read at full text
    V03  an entry given by the mathematics, set by a premise, a definition or free by result whose own text says
         that it rests on something labelled IMPORT or UNTRACED
"""
import re
import sys

STATES = ("FIXED AND TESTED", "FIXED ON FILE, NOT RE-CHECKED", "GIVEN BY THE MATHEMATICS",
          "SET BY THE DEFINITION OF THE UNITS", "SET BY A PREMISE", "A DEFINITION", "FREE BY RESULT",
          "NOT FIXED", "NOT STATED ON FILE", "FILES DISAGREE")
RESTS = {"GIVEN BY THE MATHEMATICS": "Derived in", "SET BY A PREMISE": "Premise", "A DEFINITION": "Defined in",
         "FREE BY RESULT": "Shown in"}
WEAK = re.compile(r"\b(IMPORT|UNTRACED)\b")
NOT_DONE = ("FIXED ON FILE, NOT RE-CHECKED", "NOT FIXED", "NOT STATED ON FILE", "FILES DISAGREE")
NEED = {
    "FIXED AND TESTED": ("Value", "Uncertainty", "Unit", "Fixed by", "Tested by", "Test result"),
    "FIXED ON FILE, NOT RE-CHECKED": ("Value", "Uncertainty", "Unit", "Fixed by"),
    "GIVEN BY THE MATHEMATICS": ("Value", "Derived in"),
    "SET BY THE DEFINITION OF THE UNITS": ("Value", "Unit", "Defined in"),
    "SET BY A PREMISE": ("Value", "Premise"),
    "A DEFINITION": ("Defined in",),
    "FREE BY RESULT": ("Shown in",),
    "NOT FIXED": ("Would be fixed by",),
    "NOT STATED ON FILE": ("Would be fixed by",),
    "FILES DISAGREE": ("The files say",),
}
OBS_NEED = ("What was observed", "Value", "Uncertainty", "Unit", "Source", "Quote", "Read", "Kind")
READS = ("full text", "abstract only", "compilation only", "named only", "from memory",
         "not re-read (carried from an earlier file)")
NAME = re.compile(r"^([A-Z]{3}-\d{3}):\s*(.*)$")
OBS_REF = re.compile(r"\bOBS-\d{3}\b")
LABEL = re.compile(r"^- ([A-Z][A-Za-z ]{1,40}?):\s*(.*)$")


def totals_line(n, tally):
    return "Totals: numbers %d; " % n + "; ".join("%s %d" % (s.lower(), tally[s]) for s in STATES)


def parse(text):
    """Returns (entries, loose_lines, faults). An entry: dict name, title, line, labels {label: text}."""
    entries, loose, faults = [], [], []
    cur, label = None, None
    for n, raw in enumerate(text.split("\n"), 1):
        line = raw.rstrip("\r")
        if line.startswith("#"):
            cur, label = None, None
            if line.startswith("### "):
                m = NAME.match(line[4:].strip())
                if not m:
                    faults.append(("T01", "line %d" % n, "a heading of level 3 that is not an entry name: %s" % line[4:].strip()[:60]))
                    continue
                cur = {"name": m.group(1), "title": m.group(2), "line": n, "labels": {}}
                entries.append(cur)
            continue
        if cur is None:
            loose.append((n, line))
            continue
        m = LABEL.match(line)
        if m:
            label = m.group(1)
            cur["labels"][label] = m.group(2).strip()
        elif label is not None and line.strip():
            cur["labels"][label] = (cur["labels"][label] + " " + line.strip()).strip()
    return entries, loose, faults


def empty(v):
    return v is None or v.strip() == "" or v.strip().lower().rstrip(".") == "none"


def check(text):
    entries, loose, F = parse(text)
    W = []
    seen = {}
    for e in entries:
        if e["name"] in seen:
            F.append(("T01", e["name"], "the name is used twice (lines %d and %d)" % (seen[e["name"]], e["line"])))
        seen[e["name"]] = e["line"]
    obs = {e["name"]: e for e in entries if e["name"].startswith("OBS-")}
    nums = [e for e in entries if not e["name"].startswith("OBS-")]
    for e in obs.values():
        L = e["labels"]
        for lab in OBS_NEED:
            if empty(L.get(lab)):
                F.append(("T06", e["name"], "the observation has no \"%s\"" % lab))
        read = (L.get("Read") or "").strip()
        if read and read not in READS:
            F.append(("T06", e["name"], "Read is %r; it must be one of: %s" % (read, " / ".join(READS))))
        elif read and read != "full text":
            W.append(("V02", e["name"], "the source was not read at full text (%s)" % read))
        kind = (L.get("Kind") or "").strip()
        if kind and not (kind == "RAW" or (kind.startswith("THROUGH A MODEL") and len(kind) > len("THROUGH A MODEL") + 2)):
            F.append(("T06", e["name"], "Kind is %r; it must be RAW, or THROUGH A MODEL followed by the model's name" % kind))
    tally = dict((s, 0) for s in STATES)
    weak = []
    for e in nums:
        L = e["labels"]
        if empty(L.get("What")):
            F.append(("T02", e["name"], "no \"What\""))
        state = (L.get("State") or "").strip()
        if state not in STATES:
            F.append(("T03", e["name"], "State is %r; it must be one of the ten" % state))
            continue
        tally[state] += 1
        if state in RESTS:
            m = WEAK.search(L.get(RESTS[state]) or "")
            if m:
                weak.append(e["name"])
                W.append(("V03", e["name"], "its \"%s\" says that it rests on something labelled %s" % (RESTS[state], m.group(1))))
        for lab in NEED[state]:
            if empty(L.get(lab)):
                F.append(("T02", e["name"], "its state is %s and it has no \"%s\"" % (state, lab)))
        if state == "FIXED ON FILE, NOT RE-CHECKED":
            W.append(("V01", e["name"], "fixed on file and not yet re-checked"))
        fixed = set(OBS_REF.findall(L.get("Fixed by") or ""))
        tested = set(OBS_REF.findall(L.get("Tested by") or ""))
        if state in ("FIXED AND TESTED", "FIXED ON FILE, NOT RE-CHECKED") and not empty(L.get("Fixed by")):
            if not fixed or not all(o in obs for o in fixed):
                F.append(("T04", e["name"], "\"Fixed by\" names no observation of this file, or one that is not here: %s"
                          % (", ".join(sorted(o for o in fixed if o not in obs)) or "none named")))
            for o in sorted(fixed):
                kind = (obs.get(o, {}).get("labels", {}).get("Kind") or "").strip()
                if kind and kind != "RAW" and "THROUGH A MODEL" not in (L.get("Fixed by") or ""):
                    F.append(("T09", e["name"], "it is fixed by %s, which came through a model, and \"Fixed by\" does not say so" % o))
        if state == "FIXED AND TESTED" and not empty(L.get("Tested by")):
            if not tested or not all(o in obs for o in tested):
                F.append(("T04", e["name"], "\"Tested by\" names no observation of this file, or one that is not here: %s"
                          % (", ".join(sorted(o for o in tested if o not in obs)) or "none named")))
            both = fixed & tested
            if both:
                F.append(("T05", e["name"], "the observation that tests it also fixes it: %s" % ", ".join(sorted(both))))
            for o in sorted(fixed | tested):
                read = (obs.get(o, {}).get("labels", {}).get("Read") or "").strip()
                if o in obs and read != "full text":
                    F.append(("T10", e["name"], "it is called fixed and tested, and %s was not read at full text (%s)"
                              % (o, read or "no Read")))
    want = totals_line(len(nums), tally)
    totals = [(n, l.strip()) for n, l in loose if l.strip().startswith("Totals:")]
    if len(totals) != 1:
        F.append(("T07", "the file", "the line of totals must stand exactly once (found %d). Expected: %s" % (len(totals), want)))
    elif totals[0][1] != want:
        F.append(("T07", "line %d" % totals[0][0], "the line of totals does not agree with the entries. Expected: %s" % want))
    comp = [(n, l.strip()) for n, l in loose if l.strip().startswith("Complete:")]
    if len(comp) != 1 or comp[0][1] not in ("Complete: no", "Complete: yes"):
        F.append(("T08", "the file", "the line \"Complete: no\" or \"Complete: yes\" must stand exactly once"))
    elif comp[0][1] == "Complete: yes":
        left = sum(tally[s] for s in NOT_DONE)
        if left or weak or not nums:
            F.append(("T08", "line %d" % comp[0][0],
                      "the file says it is complete while %d numbers are not fixed, or not re-checked, and %d rest on "
                      "something labelled IMPORT or UNTRACED" % (left, len(weak))))
    return {"failures": F, "warnings": W, "numbers": len(nums), "observations": len(obs), "tally": tally,
            "totals_line": want, "weak": weak}


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    quiet = "--quiet" in argv
    with open(argv[1], encoding="utf-8") as fh:
        r = check(fh.read())
    for code, where, what in r["failures"]:
        print("REFUSED %s  %s: %s" % (code, where, what))
    if not quiet:
        for code, where, what in r["warnings"]:
            print("warning %s  %s: %s" % (code, where, what))
    print("numbers: %d; observations: %d; refused: %d; warnings: %d"
          % (r["numbers"], r["observations"], len(r["failures"]), len(r["warnings"])))
    for s in STATES:
        print("  %-36s %d" % (s, r["tally"][s]))
    return 1 if r["failures"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
