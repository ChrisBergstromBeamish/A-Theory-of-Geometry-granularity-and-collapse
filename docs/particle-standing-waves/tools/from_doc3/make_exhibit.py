# make_exhibit.py: write Document 3's Appendix D and the table of result 3.4 from doc3\EXHIBIT.md, by
# script, so that every quotation reaches the page character for character (only HTML-escaped).
# Adapted from doc2\tools\make_exhibit.py (3 December 2026); doc2 is not changed.
#
# Two files are written (build.py puts them in):
#   1. parts\gen_exhibit.html, at <!--EXHIBIT--> (Appendix D): the exhibit's sections
#      "## How to read this file", "## B. ..." with "### B.1" to "### B.4", and "## C. ...", in that
#      order. Each section runs from its heading to the next "## " heading; the "---" lines that only
#      separate the file's sections are left out. "##" becomes <h3>, "###" becomes <h4>, with the ids
#      x-how, x-B, x-B1 to x-B4, x-C. Nothing else of the file is taken: its state line, the writer's
#      line, the table of sources, sections A, D, E, F and the paragraph on the premise stay in the
#      file.
#   2. parts\gen_table34.html, at <!--TABLE34-->: section D's table, rows 1 to 25, in four columns,
#      the cells of the exhibit's columns 2 to 5 ("Printed condition", "Where", "Printed as",
#      "Circumstance") character for character, only HTML-escaped and with **bold** and `code`
#      marked up. The whole text of column 2 is wrapped in <span class="pr">, and so is every stretch
#      in double quotation marks in columns 3 to 5 (the printed words those cells quote, for example
#      "fast ausschließlich" and "approximately … outside the mass M"), so that the checks treat
#      them as his printed lines (check.py exempts span.pr; check_quotes.py looks each one up in the
#      exhibits). The markup adds no character. Rows get the ids t34-1 to t34-25, and each row's first
#      cell starts with the exhibit's row number (its column "#") in <span class="rn">, outside span.pr,
#      because the cells refer to rows by number (EDIT-D3, 4 December 2026).
#
# No sentence is changed (EDITS is empty). Should the number test or the word test ever require a
# change in a sentence that is not a quotation, it is made as Document 2's program made it: an exact
# replacement in EDITS that must find its text once, listed here and in the hand-back.
#
# Markdown read here (only what these sections use): headings ## and ###, paragraphs, lists "- " and
# "1. ", tables, ```text blocks, **bold**, *italic*, `code`, [text](link), and "---".
# A link to the Lean library gets class "ll", so that check.py tests its file and line.
# Run: python -I -B -X utf8 make_exhibit.py
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
SRC = os.path.join(ART, "EXHIBIT.md")
OUT = os.path.join(ART, "parts", "gen_exhibit.html")      # build.py puts it at <!--EXHIBIT-->
OUT34 = os.path.join(ART, "parts", "gen_table34.html")    # build.py puts it at <!--TABLE34-->
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/"

EDITS = []   # (old, new): none

SECTIONS = [("## How to read this file", "x-how"), ("## B. ", "x-B"), ("## C. ", "x-C")]
SUBSECTIONS = {"### B.1 ": "x-B1", "### B.2 ": "x-B2", "### B.3 ": "x-B3", "### B.4 ": "x-B4"}

T34_HEAD = ["Printed condition (his words; comparison side)", "Where", "Printed as",
            "Circumstance (the exhibit's sorting, UNTRACED; it carries nothing)"]


def inline(s):
    """Escape, then mark up `code`, **bold**, *italic* and [text](link)."""
    out = []
    pos = 0
    # code spans first: their text is not marked up further
    for m in re.finditer(r"`([^`]+)`", s):
        out.append(("t", s[pos:m.start()]))
        out.append(("c", m.group(1)))
        pos = m.end()
    out.append(("t", s[pos:]))
    res = []
    for kind, t in out:
        if kind == "c":
            res.append("<code>%s</code>" % html.escape(t, quote=False))
            continue
        t = html.escape(t, quote=False)

        def link(m):
            text, url = m.group(1), m.group(2)
            cls = ' class="ll"' if url.startswith(PUB_URL) else ""
            return '<a%s href="%s">%s</a>' % (cls, html.escape(url), text)
        t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, t)
        t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
        t = re.sub(r"(?<![\w*])\*([^*\n]+?)\*(?![\w*])", r"<i>\1</i>", t)
        res.append(t)
    return "".join(res)


def section_lines(text, head):
    """The lines of the section whose heading line starts with head, up to the next '## '."""
    lines = text.split("\n")
    starts = [i for i, ln in enumerate(lines) if ln.startswith(head)]
    if len(starts) != 1:
        raise SystemExit("section heading not found once: " + head)
    i = starts[0]
    j = i + 1
    while j < len(lines) and not lines[j].startswith("## "):
        j += 1
    block = lines[i:j]
    while block and (not block[-1].strip() or block[-1].strip() == "---"):
        block.pop()
    return block


def md_to_html(lines, ids):
    out = []
    para = []
    i = 0

    def flush():
        if para:
            out.append("<p>%s</p>" % inline(" ".join(para)))
            para.clear()

    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            flush()
            i += 1
            continue
        if ln.startswith("```"):
            flush()
            j = i + 1
            block = []
            while not lines[j].startswith("```"):
                block.append(lines[j])
                j += 1
            out.append('<pre class="exf">%s</pre>' % html.escape("\n".join(block), quote=False))
            i = j + 1
            continue
        if ln.startswith("## ") or ln.startswith("### "):
            flush()
            level, head = (3, ln[3:]) if ln.startswith("## ") else (4, ln[4:])
            a = ids(ln)
            out.append('<h%d%s>%s</h%d>' % (level, (' id="%s"' % a) if a else "", inline(head), level))
            i += 1
            continue
        if ln.strip() == "---":
            flush()
            out.append("<hr>")
            i += 1
            continue
        if ln.startswith("| "):
            flush()
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
            head, body = cells[0], cells[2:]
            t = ['<div class="wrap"><table class="art-t">', "<thead><tr>%s</tr></thead>" %
                 "".join("<th>%s</th>" % inline(c) for c in head), "<tbody>"]
            for r in body:
                if len(r) != len(head):
                    raise SystemExit("a table row has %d cells, its head %d: %s" % (len(r), len(head), r[:2]))
                t.append("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r))
            t.append("</tbody></table></div>")
            out.append("\n".join(t))
            continue
        if ln.startswith("- ") or re.match(r"^\d+\. ", ln):
            flush()
            ordered = not ln.startswith("- ")
            items = []
            while i < len(lines) and (lines[i].startswith("- ") or re.match(r"^\d+\. ", lines[i])):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i]))
                i += 1
            tag = "ol" if ordered else "ul"
            out.append('<%s class="%s">%s</%s>' % (tag, "steps" if ordered else "plain",
                                                   "".join("<li>%s</li>" % inline(x) for x in items), tag))
            continue
        para.append(ln.strip())
        i += 1
    flush()
    return out


def heading_id(ln):
    for head, a in SECTIONS:
        if ln.startswith(head):
            return a
    for head, a in SUBSECTIONS.items():
        if ln.startswith(head):
            return a
    return None


def printed(cell):
    """A cell of columns 3 to 5: every stretch in double quotation marks wrapped in span.pr."""
    parts = re.split(r'("[^"]+")', cell)
    return "".join(('<span class="pr">%s</span>' % inline(p)) if (p.startswith('"') and p.endswith('"') and len(p) > 1)
                   else inline(p) for p in parts)


def table34(text):
    lines = section_lines(text, "## D. ")
    tab = [ln for ln in lines if ln.startswith("|")]
    if len(tab) < 3:
        raise SystemExit("no table in section D")
    head = [c.strip() for c in tab[0].strip().strip("|").split("|")]
    if head != ["#", "Printed condition", "Where", "Printed as", "Circumstance", "Why (my reading)"]:
        raise SystemExit("section D's table has other columns: %s" % head)
    rows = []
    for r in tab[2:]:
        cells = [c.strip() for c in r.strip().strip("|").split("|")]
        if len(cells) != 6:
            raise SystemExit("a row of section D's table has %d cells: %s" % (len(cells), r[:60]))
        rows.append(cells)
    nums = [r[0] for r in rows]
    if nums != [str(k) for k in range(1, 26)]:
        raise SystemExit("section D's table is not rows 1 to 25: %s" % nums)
    out = ['<div class="wrap"><table class="art-t t34">',
           "<thead><tr>%s</tr></thead>" % "".join("<th>%s</th>" % html.escape(h, quote=False) for h in T34_HEAD),
           "<tbody>"]
    for r in rows:
        # the exhibit's row number (its column "#"), shown at the start of the first cell, outside span.pr,
        # because cells of this table refer to rows by number ("row 4", "rows 16 to 19"): EDIT-D3,
        # 4 December 2026, on the controller's brief (REV-D3, "For the controlling session")
        out.append('<tr id="t34-%s"><td><span class="rn">%s</span> <span class="pr">%s</span></td><td>%s</td><td>%s</td><td>%s</td></tr>'
                   % (r[0], r[0], inline(r[1]), printed(r[2]), printed(r[3]), printed(r[4])))
    out.append("</tbody></table></div>")
    return "\n".join(out), len(rows)


def main():
    with open(SRC, encoding="utf-8") as fh:
        text = fh.read().replace("\r", "")
    for old, new in EDITS:
        if text.count(old) != 1:
            raise SystemExit("edit text not found once: " + old[:60])
        text = text.replace(old, new)
    out = []
    for head, _a in SECTIONS:
        out.extend(md_to_html(section_lines(text, head), heading_id))
    body = "\n".join(out)
    for a in ["x-how", "x-B", "x-B1", "x-B2", "x-B3", "x-B4", "x-C"]:
        if body.count(' id="%s"' % a) != 1:
            raise SystemExit("heading id not written once: " + a)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(body + "\n")
    t34, n = table34(text)
    with open(OUT34, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(t34 + "\n")
    print("wrote", OUT, "bytes", len(body.encode("utf-8")),
          "h3", len(re.findall(r"<h3", body)), "h4", len(re.findall(r"<h4", body)),
          "pre", body.count('<pre class="exf">'), "tables", body.count("<table"))
    print("wrote", OUT34, "bytes", len(t34.encode("utf-8")), "rows", n,
          "span.pr", t34.count('<span class="pr">'))


if __name__ == "__main__":
    main()
