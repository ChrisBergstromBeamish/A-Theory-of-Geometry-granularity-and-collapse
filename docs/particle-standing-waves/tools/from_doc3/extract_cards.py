# extract_cards.py: read the Lean sources that Document 3 ("The Two Circumstances in Which Einstein's
# Definition of Conservation Holds") cites and write cards.json, character for character. Adapted from
# doc6\tools\extract_cards.py (3 December 2026); doc6 is not changed.
#
# The method is Document 6's:
#   1. The cards are read from the local clone of the PUBLIC repository (lean-proofs, folder
#      general-relativity), because that is what every link on the page opens. The working copy
#      (LEAN\gemini) is compared declaration by declaration; a difference is written
#      to cards_list.txt and printed, and it does not stop the program (a Lean writer may be adding
#      statements to the working copy while the page is built).
#   2. The files are the general files Document 3 cites by {{G:name}} (Circumstances.lean,
#      CircumstancesCounterexamples.lean and AtOnce.lean among them) and the older files it cites by
#      {{L:name}} (SameClock, CountFromConservation, FrameSizeND, GlobalForms, SR/FromConservation,
#      AgreementIsNotConfirmation).
# For every declaration: its full name, kind, file, line (the public clone's), docstring (raw, as in
# the source), statement (theorem: up to its ":="; definition: the whole declaration), the text of
# the whole declaration, sha256 of the statement, whether the working copy holds the same
# declaration at the same line, and its link.
# Every declaration of every file is taken; which of them stand on the page is decided by build.py.
# Run: python -I -B -X utf8 extract_cards.py
import hashlib
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
GEM = r"LEAN\gemini"
PUB = r"SITES\lean-proofs\general-relativity"
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/"

FILES = [
    "Proofs/ConservationGeneral.lean",
    "Proofs/AnyClock.lean",
    "Proofs/BianchiGeneral.lean",
    "Proofs/General/DoesNotImply.lean",
    "Proofs/General/Clock.lean",
    "Proofs/General/Scale.lean",
    "Proofs/General/Motion.lean",
    "Proofs/General/Curvature.lean",
    "Proofs/General/CausalBoundary.lean",
    "Proofs/General/Circumstances.lean",
    # EDIT-D3 (4 December 2026), REV-D3's B-3: the two general files public since (lean-proofs 7569cad
    # and f2279e0), whose statements now get cards
    "Proofs/General/CircumstancesCounterexamples.lean",
    "Proofs/General/AtOnce.lean",
    "Proofs/FieldEquations/SameClock.lean",
    "Proofs/HiddenStaticConstant/CountFromConservation.lean",
    "Proofs/Frames/FrameSizeND.lean",
    "Proofs/Frames/GlobalForms.lean",
    "Proofs/SR/FromConservation.lean",
    "Proofs/HiddenStaticConstant/AgreementIsNotConfirmation.lean",
]

DECL = re.compile(
    r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
    r"(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)")
BOUNDARY = re.compile(r"^(/--|/-!|#print|#check|end\b|namespace\b|section\b|open\b|variable\b|"
                      r"set_option\b|@\[|(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                      r"(?:theorem|lemma|def|abbrev|structure|inductive|instance|class)\s)")


def read_lines(path):
    with open(path, "r", encoding="utf-8", newline="") as fh:
        text = fh.read().replace("\r", "")
    return text, text.split("\n")


def docstring_before(lines, i):
    j = i - 1
    while j >= 0 and lines[j].lstrip().startswith("@["):
        j -= 1
    if j < 0 or not lines[j].rstrip().endswith("-/"):
        return None
    k = j
    while k >= 0 and "/--" not in lines[k]:
        if "/-!" in lines[k] or (k < j and lines[k].rstrip().endswith("-/")):
            return None
        k -= 1
    if k < 0:
        return None
    return "\n".join(lines[k:j + 1])


def theorem_statement(block):
    out = []
    for ln in block:
        s = ln.lstrip()
        w = re.search(r"\s+where\s*$", ln)
        if w and ":=" not in ln:
            out.append(ln[:w.start()].rstrip())
            return "\n".join(out)
        m = re.search(r":=\s*by\b", ln)
        if m:
            out.append(ln[:m.start()].rstrip())
            return "\n".join(out)
        if ln.rstrip().endswith(":="):
            out.append(ln.rstrip()[:-2].rstrip())
            return "\n".join(out)
        if " := " in ln and not s.startswith("let "):
            out.append(ln[:ln.index(" := ")].rstrip())
            return "\n".join(out)
        out.append(ln)
    return "\n".join(out)


def parse(path):
    text, lines = read_lines(path)
    stack = []
    decls = []
    n = len(lines)
    for i, ln in enumerate(lines):
        m_ns = re.match(r"^namespace\s+(\S+)", ln)
        if m_ns:
            stack.append(("ns", m_ns.group(1)))
            continue
        m_sec = re.match(r"^section\b\s*(\S*)", ln)
        if m_sec:
            stack.append(("sec", m_sec.group(1)))
            continue
        m_end = re.match(r"^end\b\s*(\S*)", ln)
        if m_end:
            if stack:
                stack.pop()
            continue
        m = DECL.match(ln)
        if not m:
            continue
        kind, name = m.group(1), m.group(2)
        j = i + 1
        while j < n and not BOUNDARY.match(lines[j]):
            j += 1
        block = lines[i:j]
        while block and block[-1].strip() == "":
            block.pop()
        ns = ".".join(p for k, p in stack if k == "ns" and p)
        full = (ns + "." + name) if ns else name
        if kind in ("theorem", "lemma", "instance"):
            stmt = theorem_statement(block)
        else:
            stmt = "\n".join(block)
        decls.append({
            "name": name, "full": full, "kind": kind, "line": i + 1,
            "doc": docstring_before(lines, i), "statement": stmt,
            "text": "\n".join(block),
        })
    return text, decls


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def main():
    cards = []
    files = []
    notes = []
    for rel in FILES:
        pub_path = os.path.join(PUB, rel.replace("/", os.sep))
        gem_path = os.path.join(GEM, rel.replace("/", os.sep))
        if not os.path.exists(pub_path):
            raise SystemExit("no public copy of " + rel)
        ptext, pdecls = parse(pub_path)
        wtext, wdecls = parse(gem_path) if os.path.exists(gem_path) else ("", [])
        if not os.path.exists(gem_path):
            notes.append("NOTE %s: no working copy" % rel)
        wby = {d["full"]: d for d in wdecls}
        identical = ptext == wtext
        files.append({"file": rel, "lines": ptext.count("\n") + 1, "sha256_public": sha(ptext),
                      "sha256_working": sha(wtext) if wtext else None,
                      "working_identical": identical, "declarations": len(pdecls)})
        if not identical:
            notes.append("NOTE %s: the working copy differs from the public clone (%d declarations "
                         "in the public clone, %d in the working copy)" % (rel, len(pdecls), len(wdecls)))
        for d in pdecls:
            w = wby.get(d["full"])
            d["file"] = rel
            d["stmt_sha256"] = sha(d["statement"])
            d["published"] = True
            d["working_same_text"] = bool(w is not None and w["text"] == d["text"])
            d["working_line"] = w["line"] if w else None
            if w is None or w["text"] != d["text"]:
                notes.append("NOTE %s: %s differs in the working copy" % (rel, d["full"]))
            d["url"] = PUB_URL + rel + "#L" + str(d["line"])
            cards.append(d)
    out = {"source": "public clone " + PUB, "files": files, "cards": cards}
    with open(os.path.join(ART, "cards.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(ART, "cards_list.txt"), "w", encoding="utf-8", newline="\n") as fh:
        for f in files:
            fh.write("FILE %s lines=%d decls=%d working_identical=%s\n" % (
                f["file"], f["lines"], f["declarations"], f["working_identical"]))
        for n in notes:
            fh.write(n + "\n")
        for c in cards:
            fh.write("%s\t%s\t%s:%d\tworking_line=%s\tsame=%s\n" % (
                c["full"], c["kind"], c["file"], c["line"], c["working_line"], c["working_same_text"]))
    print("cards", len(cards))
    for f in files:
        print(f["file"], f["declarations"], "working copy identical" if f["working_identical"] else "WORKING COPY DIFFERS")
    moved = [n for n in notes if "differs in the working copy" in n]
    print("declarations whose text differs in the working copy:", len(moved))
    for n in moved[:20]:
        print("  ", n)


if __name__ == "__main__":
    main()
