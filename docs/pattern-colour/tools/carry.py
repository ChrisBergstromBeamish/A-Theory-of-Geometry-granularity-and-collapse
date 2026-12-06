# carry.py: copies the author's approved prose of the published colour pattern page word for word into
# the parts of pattern-colour.html (BUILD-pattern-colour, 6 December 2026). The source is the published
# page's markdown, Internal-Spaces\Color\Patterns.md of the published clone (v2.11.0, "III-pat-col").
# What it does, for each passage named in PASSAGES (a range of source lines):
#   1. reads the lines exactly; paragraphs, tables, headings, <details> blocks and display mathematics
#      are kept in their order;
#   2. converts the markdown to HTML: **bold** to <b>, `code` to <code>, a link's text kept and its address
#      dropped, a trailing list of links ("[a](x) · [b](y)" at the end of a paragraph or a cell) dropped
#      (they point at pages of the published site, not of this repository);
#   3. converts each piece of LaTeX mathematics to plain HTML with Unicode symbols, wrapped in
#      <span class="m"> (inline) or <span class="eq m"> (display), so the words around it are untouched;
#   4. marks in place each sentence the SPEC lists as made out of date (L1 to L12), by an exact substring
#      of the source, with a small link to its line in Section 7.6 (the sentence itself is not changed);
#   5. applies the replacements of REPL (an exact substring of the source; each is ours, shown in a
#      span.repl, and listed in 7.6): only the message number of L10;
#   6. writes ..\parts\carry_<name>.html, one <div class="approved"> per passage.
# A substring that is not found, or found more than once, stops the program.
# Run: python -I -B -X utf8 carry.py
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(os.path.dirname(HERE), "parts")
SRC = (r"SITES\general-relativity\Internal-Spaces\Color"
       r"\Patterns.md")

# (name, first line, last line, the label shown above the passage)
PASSAGES = [
    ("abstract", 5, 5, "The published page's abstract"),
    ("pattern", 7, 16, "The published page's “The pattern of this space”"),
    ("summaries", 870, 897, "The published page's three summaries (its §8)"),
    ("inventory", 52, 52, "The published page's inventory of the listing (V)"),
    ("inventory2", 167, 169, "The published page's inventory of the listing (V, continued)"),
    ("predicates", 175, 181, "The published page's three predicates (P)"),
    ("ratio", 183, 185, "The published page's evidence (P): the hadron-to-muon ratio"),
    ("denominator", 222, 222, "The published page's evidence (P): the denominators"),
    ("missing", 250, 250, "The published page's evidence (P): what is missing"),
    ("pion", 252, 266, "The published page's evidence (P): the neutral pion"),
    ("likes", 289, 299, "The published page's evidence (P): like shares and resolved tracks"),
    ("searches", 301, 311, "The published page's evidence (P): isolated products, the free-quark searches"),
    ("match", 455, 462, "The published page's match table (M)"),
    ("leaves", 721, 741, "The published page's “What the pattern leaves” (L), with its search reach"),
    ("codes", 45, 50, "The published page's codes of the inventory (V)"),
    ("obligations", 776, 787, "The published page's scope and obligations (its §1)"),
    ("method", 789, 793, "The published page's method (its §2)"),
    ("tests", 855, 866, "The published page's completion tests (its §7)"),
]

# Sentences listed in 7.6 as made out of date; each is marked where it stands, not changed.
# (passage, exact substring of the source, the mark)
MARKS = [
    ("abstract", "Physical admission stops at the complete-packet action-phase comparison.", "L1"),
    ("pattern", "Which of these waves is a complete physical packet remains undetermined.", "L1"),
    ("pattern", "Which colour comparison closes a complete packet, which wave a tagged whole prepares, and how that wave produces the readings of the experiments.", "L1"),
    ("obligations", "The explicit physical image stops at \\(G_C\\).", "L1"),
    ("tests", "**Stopped at the physical \\(G_C\\).**", "L1"),
    ("obligations", "CC-P04 states “\\(R_C(h)=J_C[s_C(h)]\\) in action units, with marked reflection as candidate physical reversal.” **UNTRACED**, I-col §3.", "L3"),
    ("summaries", "CC-P04 is the physical whole-readout identification.", "L3"),
    ("summaries", "The measured-anchor matrix has shape \\(0\\times3\\).", "L11"),
    ("summaries", "while the reduced curvature period is \\(2\\pi I\\) for every positive \\(I\\).", "L12"),
    ("denominator", "lie between 3455.6 and 3540.1, 166 to 170 times the listing’s hadronic-to-muonic \\(Z\\) width ratio", "L13"),
]

# Replacements (ours): (passage, exact substring of the source, the new text, the mark)
REPL = [
    ("obligations", "**HINT**, `msg_793`, 29 November 2026, no ruling ID supplied.", "**HINT**, 29 November 2026.", "L10"),
]

GREEK = {
    "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ε", "varepsilon": "ε", "zeta": "ζ",
    "eta": "η", "theta": "θ", "vartheta": "ϑ", "iota": "ι", "kappa": "κ", "lambda": "λ", "mu": "μ",
    "nu": "ν", "xi": "ξ", "pi": "π", "rho": "ρ", "sigma": "σ", "tau": "τ", "phi": "ϕ", "varphi": "φ",
    "chi": "χ", "psi": "ψ", "omega": "ω", "Gamma": "Γ", "Delta": "Δ", "Theta": "Θ", "Lambda": "Λ",
    "Xi": "Ξ", "Pi": "Π", "Sigma": "Σ", "Phi": "Φ", "Psi": "Ψ", "Omega": "Ω", "ell": "ℓ",
}
SYMS = {
    "varnothing": "∅", "emptyset": "∅", "le": "≤", "leq": "≤", "ge": "≥", "geq": "≥", "pm": "±", "mp": "∓",
    "times": "×", "setminus": "∖", "cap": "∩", "cup": "∪", "ne": "≠", "neq": "≠", "in": "∈",
    "notin": "∉", "forall": "∀", "exists": "∃", "subseteq": "⊆", "subset": "⊂", "to": "→",
    "mapsto": "↦", "rightarrow": "→", "lvert": "|", "rvert": "|", "cdot": "·", "circ": "°", "sum": "Σ",
    "int": "∫", "infty": "∞", "ldots": "…", "dots": "…", "cdots": "⋯", "mid": " | ", "partial": "∂",
    "approx": "≈", "sim": "∼", "otimes": "⊗", "oplus": "⊕", "wedge": "∧", "langle": "⟨",
    "rangle": "⟩", "dagger": "†", "sqrt": "√", "prime": "′", "cos": " cos ", "sin": " sin ", "exp": "exp",
    "ln": "ln ", "log": "log ", "det": "det ", "lim": "lim", "max": "max", "min": "min",
}
SPACES = {",": "\u2009", ";": " ", ":": " ", "!": "", " ": " ", "quad": "\u2003", "qquad": "\u2003\u2003"}
BB = {"R": "ℝ", "Z": "ℤ", "N": "ℕ", "Q": "ℚ", "C": "ℂ", "E": "𝔼"}
CAL = {"S": "𝒮", "A": "𝒜", "L": "ℒ", "O": "𝒪", "W": "𝒲", "G": "𝒢", "M": "ℳ", "F": "ℱ", "P": "𝒫"}
FRAC = {("1", "2"): "½", ("3", "2"): "3/2", ("1", "4"): "¼", ("3", "4"): "¾"}


class Tex:
    def __init__(self, s):
        self.s = s
        self.i = 0

    def peek(self):
        return self.s[self.i] if self.i < len(self.s) else ""

    def group(self):
        """The next argument: a {group}, a \\command, or one character."""
        while self.peek() == " ":
            self.i += 1
        c = self.peek()
        if c == "{":
            self.i += 1
            return self.seq(close="}")
        if c == "\\":
            return self.command()
        self.i += 1
        return self.char(c)

    def raw_group(self):
        while self.peek() == " ":
            self.i += 1
        if self.peek() == "{":
            depth = 0
            start = self.i
            while self.i < len(self.s):
                if self.s[self.i] == "{":
                    depth += 1
                elif self.s[self.i] == "}":
                    depth -= 1
                    if depth == 0:
                        self.i += 1
                        return self.s[start + 1:self.i - 1]
                self.i += 1
            raise SystemExit("unclosed group in: " + self.s)
        if self.peek() == "\\":
            m = re.match(r"\\([A-Za-z]+)", self.s[self.i:])
            self.i += len(m.group(0))
            return "\\" + m.group(1)
        c = self.peek()
        self.i += 1
        return c

    def char(self, c):
        if c == "-":
            return "−"
        if c == "<":
            return "\u0003"
        if c == ">":
            return "\u0004"
        if c == "&":
            return "&amp;"
        if c == "'":
            return "′"
        return c

    def command(self):
        m = re.match(r"\\([A-Za-z]+|.)", self.s[self.i:])
        if not m:
            raise SystemExit("bad command in: " + self.s)
        self.i += len(m.group(0))
        name = m.group(1)
        if name in SPACES:
            return SPACES[name]
        if name in ("{", "}"):
            return name
        if name == "%":
            return "%"
        if name in GREEK:
            return GREEK[name]
        if name == "rm":
            return ""
        if name in ("text", "textrm"):
            return html.escape(self.raw_group(), quote=False)
        if name == "operatorname":
            return Tex(self.raw_group()).seq() + " "
        if name == "mathrm":
            return Tex(self.raw_group()).seq()
        if name == "mathbb":
            a = self.raw_group()
            return BB.get(a, a)
        if name == "mathcal":
            a = self.raw_group()
            return CAL.get(a, a)
        if name == "mathbf":
            return "<b>" + Tex(self.raw_group()).seq() + "</b>"
        if name in ("tfrac", "frac", "dfrac"):
            a = Tex(self.raw_group()).seq()
            b = Tex(self.raw_group()).seq()
            if (a, b) in FRAC:
                return FRAC[(a, b)]
            wrap = lambda x: x if re.fullmatch(r"[\w.ℓ]+", re.sub(r"<[^>]+>", "", x)) else "(" + x + ")"
            return wrap(a) + "/" + wrap(b)
        if name == "binom":
            a = Tex(self.raw_group()).seq()
            b = Tex(self.raw_group()).seq()
            return "C(%s, %s)" % (a, b)
        if name == "bar":
            return self.group() + "\u0304"
        if name in ("left", "right", "big", "Big", "bigl", "bigr"):
            return ""
        if name in SYMS:
            return SYMS[name]
        raise SystemExit("unknown command \\%s in: %s" % (name, self.s))

    def seq(self, close=None):
        out = []
        while self.i < len(self.s):
            c = self.peek()
            if close and c == close:
                self.i += 1
                return "".join(out)
            if c == "{":
                self.i += 1
                out.append(self.seq(close="}"))
            elif c == "\\":
                out.append(self.command())
            elif c in "_^":
                self.i += 1
                arg = self.group()
                tag = "sub" if c == "_" else "sup"
                if tag == "sup" and arg == "°":
                    out.append("°")
                else:
                    out.append("<%s>%s</%s>" % (tag, arg, tag))
            elif c == " ":
                self.i += 1
            else:
                self.i += 1
                out.append(self.char(c))
        if close:
            raise SystemExit("unclosed { in: " + self.s)
        return "".join(out)


def tex(s):
    out = Tex(s.strip()).seq()
    # spaces round relations and binary signs, as a reader expects them (display only)
    out = re.sub(r"\s*(=|≤|≥|≠|∈|∉|⊆|∖|∩|\u0003|\u0004)\s*", r" \1 ", out)
    out = re.sub(r"(?<=[\d)])\s*±\s*(?=\d)", " ± ", out)
    out = re.sub(r"\s*×\s*", " × ", out)
    out = re.sub(r" {2,}", " ", out).strip()
    return out.replace("\u0003", "&lt;").replace("\u0004", "&gt;")


MATH = re.compile(r"\\\((.+?)\\\)|\\\[(.+?)\\\]", re.S)
LINK = r"\[(?:[^\[\]]|\\\[|\\\])*?\]\([^)]*\)"
TRAIL = re.compile(r"(?:\s*(?:·\s*)?" + LINK + r")+\s*$")


def inline(md):
    """Markdown and mathematics of one paragraph or cell to HTML."""
    md = TRAIL.sub("", md)
    # protect the mathematics first
    store = []

    def keep(m):
        if m.group(1) is not None:
            store.append('<span class="m">%s</span>' % tex(m.group(1)))
        else:
            store.append('<span class="eq m">%s</span>' % tex(m.group(2)))
        return "\u0000%d\u0000" % (len(store) - 1)

    md = MATH.sub(keep, md)
    md = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", md)   # links: the text stays, the address goes
    md = html.escape(md, quote=False)
    md = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", md)
    md = re.sub(r"(?<![\w*])\*([^*]+?)\*(?![\w*])", r"<i>\1</i>", md)
    md = re.sub(r"`([^`]+)`", r"<code>\1</code>", md)
    md = re.sub("\u0000(\\d+)\u0000", lambda m: store[int(m.group(1))], md)
    return md.strip()


def split_row(line):
    """The cells of a markdown table row; a | inside mathematics does not split."""
    cells, cur, depth, i = [], [], 0, 0
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    while i < len(s):
        if s.startswith("\\(", i):
            depth += 1
        elif s.startswith("\\)", i):
            depth -= 1
        if s[i] == "|" and depth == 0 and (i == 0 or s[i - 1] != "\\"):
            cells.append("".join(cur))
            cur = []
        else:
            cur.append(s[i])
        i += 1
    cells.append("".join(cur))
    return [c.strip() for c in cells]


def convert(lines):
    out = []
    i = 0
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if not s or re.fullmatch(r'<a id="[^"]*"></a>', s):
            i += 1
            continue
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i])
                i += 1
            head = split_row(rows[0])
            body = [split_row(r) for r in rows[2:]]
            t = ['<div class="wrap"><table>', "<tr>" + "".join("<th>%s</th>" % inline(c) for c in head) + "</tr>"]
            for r in body:
                t.append("<tr>" + "".join("<td>%s</td>" % inline(c) for c in r) + "</tr>")
            t.append("</table></div>")
            out.append("\n".join(t))
            continue
        m = re.match(r"(#{1,4})\s+(.*)", s)
        if m:
            out.append("<h4>%s</h4>" % inline(m.group(2)))
            i += 1
            continue
        if s.startswith("<details"):
            m2 = re.search(r"<summary>(.*?)</summary>", s)
            out.append('<details><summary>%s</summary>' % (m2.group(1) if m2 else "See the math"))
            i += 1
            continue
        if s == "</details>":
            out.append("</details>")
            i += 1
            continue
        if s.startswith("\\["):
            buf = []
            while i < len(lines):
                buf.append(lines[i].strip())
                if lines[i].strip().endswith("\\]"):
                    i += 1
                    break
                i += 1
            out.append("<p>%s</p>" % inline(" ".join(buf)))
            continue
        # a paragraph: this line and the lines after it until a blank line or a block
        buf = [s]
        i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].strip().startswith(("|", "#", "<details", "</details>")):
            buf.append(lines[i].strip())
            i += 1
        h = inline(" ".join(buf))
        if h:                      # a paragraph that was only a list of links is left out
            out.append("<p>%s</p>" % h)
    return "\n".join(out)


def main():
    with open(SRC, encoding="utf-8") as fh:
        src = fh.read().replace("\r", "").split("\n")
    used_marks = set()
    used_repl = set()
    for name, a, b, label in PASSAGES:
        lines = src[a - 1:b]
        text = "\n".join(lines)
        for k, (p, old, new, mark) in enumerate(REPL):
            if p != name:
                continue
            if text.count(old) != 1:
                raise SystemExit("REPL %s found %d times in %s" % (mark, text.count(old), name))
            text = text.replace(old, "\u0001R%d\u0001" % k)
            used_repl.add(k)
        for k, (p, old, mark) in enumerate(MARKS):
            if p != name:
                continue
            if text.count(old) != 1:
                raise SystemExit("MARK %s found %d times in %s" % (mark, text.count(old), name))
            text = text.replace(old, "\u0002S%d\u0002" % k + old + "\u0002E%d\u0002" % k)
            used_marks.add(k)
        body = convert(text.split("\n"))
        for k, (p, old, new, mark) in enumerate(REPL):
            if p == name:
                body = body.replace("\u0001R%d\u0001" % k,
                                    '<span class="repl">%s</span><a class="lmark" href="#%s">%s</a>'
                                    % (inline(new), mark, mark))
        for k, (p, old, mark) in enumerate(MARKS):
            if p == name:
                body = body.replace("\u0002S%d\u0002" % k, '<span class="lflag">')
                body = body.replace("\u0002E%d\u0002" % k, '</span><a class="lmark" href="#%s">%s</a>' % (mark, mark))
        if re.search("[\u0000-\u0002]", body):
            raise SystemExit("a mark crossed a block in " + name)
        div = ('<div class="approved" id="ap-%s">\n<p class="src-lab">%s · approved prose, carried word for word '
               '(source lines %d to %d)</p>\n%s\n</div>\n' % (name, html.escape(label, quote=False), a, b, body))
        with open(os.path.join(PARTS, "carry_%s.html" % name), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(div)
        print("wrote carry_%s.html (%d lines)" % (name, b - a + 1))
    if len(used_marks) != len(MARKS) or len(used_repl) != len(REPL):
        raise SystemExit("a mark or a replacement was not used")


if __name__ == "__main__":
    main()
