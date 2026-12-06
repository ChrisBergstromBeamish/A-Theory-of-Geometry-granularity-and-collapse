"""One-off wording fixes for DERIVE-T.md (the word check and the quotation checker's pairing).

Run: python -I -B -X utf8 fix_words.py <path to DERIVE-T.md>   (each old text must occur exactly once)
"""
import sys

path = sys.argv[1]
text = open(path, encoding="utf-8").read()
pairs = [
    ('Document 5\'s ATONCE_GENERAL (sections 0, 1, 3, 6, 10) and ATONCE_SUPPLEMENT (Theorem T, T1 to T3, sections 8 and 9); CHECK-ATONCE (sections 0, 5, 11) and CHECK-ATONCE2 (sections 0, 2, 8, 10 to 12); AT_ONCE v0.4 whole and v0.5\'s row T;',
     'Document 5\'s ATONCE_GENERAL (sections 0, 1, 3, 6, 10) and ATONCE_SUPPLEMENT (Theorem T, T1 to T3, sections 8 and 9); CHECK-ATONCE (sections 0, 5, 11) and CHECK-ATONCE2 (sections 0, 2, 8, 10 to 12); AT_ONCE v0.4 whole and v0.5\'s row T;'),
    ('PHYSICS_RULES (rules 7 to 14)', 'PHYSICS_RULES (its items 7 to 14)'),
    ('the rule-8 list', 'its list of the premises of general relativity'),
    ('the momentum SPEC\'s row "The time"', 'the momentum SPEC\'s row ‘The time’'),
    ('(the archive\'s header: ‘the "at once" time of msg_611’)', '(the archive\'s header calls it the at-once time of msg_611)'),
    ('the earlier proof state ‘So "at once" has to name its time, and naming it is a premise.’',
     'the earlier proof state ‘So “at once” has to name its time, and naming it is a premise.’'),
    ('1. point 4 restated (every clock and ruler changes at once when the count moves, and light does not carry the change);',
     '1. point 4 restated (every clock and ruler changes at once when [the amount of energy] moves, and light does not carry the change);'),
    ('(ii) The chain rule; τ′/r', '(ii) The derivative of a composite function; τ′/r'),
    ('the author, 1 December 2026, msg_1004: "It\'s local"', 'the author, 1 December 2026, msg_1004: “It\'s local”'),
    ('Everything else here (the readings, rule 8, the alarms)', 'Everything else here (the readings, section 14, the alarms)'),
]
for old, new in pairs:
    n = text.count(old)
    if n != 1:
        print(f"SKIP ({n} occurrences): {old[:70]}")
        continue
    text = text.replace(old, new)
    print(f"done: {old[:70]}")
# the catalog search strings of section 17: straight quotes to single curly quotes
start = text.index("- Catalog searches run (all with `--line`):")
end = text.index("\n", start)
line = text[start:end]
out, opening = [], True
for ch in line:
    if ch == '"':
        out.append("‘" if opening else "’")
        opening = not opening
    else:
        out.append(ch)
text = text[:start] + "".join(out) + text[end:]
print("section 17 quotes: single curly")
open(path, "w", encoding="utf-8").write(text)
