# carry.py: the published page's prose and tables, carried word for word onto ..\pattern-charge-coupling.html.
# Written 6 December 2026 (BUILD of pattern-charge-coupling, wave 6). Not a program: build.py and check.py import it.
# Source: the published page "III-pat-ec · The pattern of the charge-coupling space" (29 November 2026), its
# Markdown file. Each block is cut from the file by program (never typed by hand) and turned into HTML:
#   - the words outside mathematics are kept exactly (check.py compares them, word for word, with the file);
#   - each piece of mathematics \( ... \) is written in Unicode and HTML (sub, sup) inside <span class="mx m">;
#   - Markdown marks: **bold** -> <b>, *italic* -> <i>, `code` -> <code>, [words](target) -> the words
#     (the targets are pages of the published site, not of this repository);
#   - a table's cells are split at "|" outside mathematics only.
import html
import re

SRC = (r"SITES\general-relativity\Internal-Spaces"
       r"\Charge-Coupling\Patterns.md")

# key -> (kind, the line the block starts at or follows)
#   "para": the paragraph whose first line starts with the text; "table": the first table after the line
BLOCKS = {
    "abstract": ("para", "**Abstract.**"),
    "glance": ("table", "## The pattern of this space"),
    "frozen_rows": ("table", "### Every frozen row"),
    "frozen_rows_note": ("para", "The 41 named wholes"),
    "v_charge": ("table", "### Charge, signed response and separation"),
    "v_charge_note": ("para", "Sources for the table are the named entries"),
    "v_spin_intro": ("para", "The number in each row has the units printed here."),
    "v_spin": ("table", "### Spin, induced response and spatial structure"),
    "v_spin_note": ("para", "The evidence gives the instruments and reduced values"),
    "population": ("table", "### Population count"),
    "population_note": ("para", "These are exact counts of **assignments**."),
    "p_table": ("table", "## P · The pattern"),
    "p_z": ("para", "For the receiver observable itself define"),
    "a_anchors": ("para", "**Anchors.** The eligible set"),
    "a_table": ("table", "**Constraints.**"),
    "a_note": ("para", "No observation serves as both fixing input"),
    "l_table": ("table", "## L · What the pattern leaves"),
    "l_travels": ("para", "What travels to the closing document"),
    "scope_intro": ("para", "The claims concern a signed-source receiver"),
    "scope_table": ("table", "## 1. Scope"),
    "not_required": ("para", "**Obligations that we are not required to follow.**"),
    "method": ("para", "Work backward from each instrument reading"),
    "trace": ("table", "## 6. Mathematical traceability"),
    "complete": ("table", "## 7. Definition of completeness and completion tests"),
    "complete_note": ("para", "The frame-specific force interval is"),
    "child": ("para", "**For a child.**"),
    "teacher": ("para", "**For a physics teacher.**"),
    "theorist": ("para", "**For a theoretical physicist.**"),
}

GREEK = dict(alpha="α", beta="β", gamma="γ", delta="δ", epsilon="ϵ", varepsilon="ε", zeta="ζ", eta="η",
             theta="θ", kappa="κ", lambda_="λ", mu="μ", nu="ν", xi="ξ", pi="π", rho="ρ", sigma="σ", tau="τ",
             phi="φ", varphi="φ", chi="χ", psi="ψ", omega="ω", Gamma="Γ", Delta="Δ", Theta="Θ", Lambda="Λ",
             Xi="Ξ", Pi="Π", Sigma="Σ", Upsilon="Υ", Phi="Φ", Psi="Ψ", Omega="Ω")
GREEK["lambda"] = GREEK.pop("lambda_")
SYMB = dict(lvert="|", rvert="|", vert="|", times="×", pm="±", mp="∓", to="→", rightarrow="→", le="≤", leq="≤",
            ge="≥", geq="≥", ne="≠", neq="≠", notin="∉", varnothing="∅", emptyset="∅", ldots="…",
            dots="…", cdots="⋯", cdot="·", infty="∞", partial="∂", nabla="∇", ell="ℓ", hbar="ħ", cap="∩", cup="∪",
            setminus="∖", subseteq="⊆", subset="⊂", approx="≈", sim="∼", prime="′", quad="\u2003",
            qquad="\u2003\u2003", langle="⟨", rangle="⟩", lbrace="{", rbrace="}")
SYMB["in"] = "∈"
WORDFN = {"cos", "sin", "tan", "ln", "log", "exp", "det", "max", "min", "lim"}
TEXTCMD = {"mathrm", "text", "mathit", "operatorname", "textrm", "mathsf"}
IGNORE = {"rm", "left", "right", "big", "Big", "bigl", "bigr", "displaystyle", "limits", "nolimits"}
CAL = {"L": "𝓛", "A": "𝒜", "S": "𝒮", "O": "𝒪", "M": "𝓜", "T": "𝒯", "R": "ℛ", "I": "ℐ", "E": "ℰ"}
HALF = {("1", "2"): "½", ("1", "3"): "⅓", ("2", "3"): "⅔", ("1", "4"): "¼", ("3", "4"): "¾"}
COMBINE = {"bar": "\u0304", "hat": "\u0302", "tilde": "\u0303", "dot": "\u0307", "vec": "\u20d7"}


def read_src():
    with open(SRC, encoding="utf-8") as fh:
        return fh.read().split("\n")


# ---------------------------------------------------------------- the blocks, cut from the file
def extract(key, lines=None):
    """The block's Markdown text, exactly as the file has it."""
    lines = lines if lines is not None else read_src()
    kind, start = BLOCKS[key]
    hits = [i for i, ln in enumerate(lines) if ln.startswith(start)]
    if len(hits) != 1:
        raise SystemExit("carry: %d lines start with %r" % (len(hits), start))
    i = hits[0]
    if kind == "para":
        out = []
        while i < len(lines) and lines[i].strip():
            out.append(lines[i])
            i += 1
        return "\n".join(out)
    i += 1
    while i < len(lines) and not lines[i].lstrip().startswith("|"):
        i += 1
    out = []
    while i < len(lines) and lines[i].lstrip().startswith("|"):
        out.append(lines[i])
        i += 1
    return "\n".join(out)


# ---------------------------------------------------------------- mathematics
def _tokens(s):
    i, out = 0, []
    while i < len(s):
        c = s[i]
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+)", s[i:])
            if m:
                out.append(("cmd", m.group(1)))
                i += m.end()
                continue
            out.append(("esc", s[i + 1] if i + 1 < len(s) else ""))
            i += 2
            continue
        out.append(("ch", c))
        i += 1
    return out


class _Math:
    def __init__(self, s):
        self.t = _tokens(s)
        self.i = 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def take(self):
        tok = self.peek()
        self.i += 1
        return tok

    def group(self):
        """Up to the matching close brace (the open brace already taken)."""
        out = []
        while self.peek() is not None and self.peek() != ("ch", "}"):
            out.append(self.item())
        self.take()
        return "".join(out)

    def arg(self):
        """One argument: a braced group, or one token."""
        while self.peek() == ("ch", " "):
            self.take()
        tok = self.peek()
        if tok is None:
            return ""
        if tok == ("ch", "{"):
            self.take()
            return self.group()
        return self.item()

    def raw_arg(self):
        """An argument's plain characters (for \\frac's digits and \\mathcal's letter)."""
        while self.peek() == ("ch", " "):
            self.take()
        if self.peek() == ("ch", "{"):
            self.take()
            out = []
            depth = 1
            while self.peek() is not None:
                k, v = self.take()
                if (k, v) == ("ch", "{"):
                    depth += 1
                if (k, v) == ("ch", "}"):
                    depth -= 1
                    if depth == 0:
                        break
                out.append(v if k != "cmd" else "\\" + v)
            return "".join(out)
        k, v = self.take()
        return v

    def item(self):
        k, v = self.take()
        if k == "ch":
            if v == "{":
                return self.group()
            if v == "}":
                return ""
            if v in "^_":
                body = self.arg()
                return ("<sup>%s</sup>" if v == "^" else "<sub>%s</sub>") % body
            if v == "-":
                return "−"
            if v == "'":
                return "′"
            if v == "~":
                return "\u00a0"
            if v == " ":
                return ""          # a space in TeX mathematics is not printed
            return html.escape(v)
        if k == "esc":
            return {",": "\u2009", " ": " ", ";": " ", ":": " ", "!": "", "{": "{", "}": "}", "|": "‖",
                    "\\": " ", "%": "%", "&": "&amp;", "_": "_", "#": "#"}.get(v, html.escape(v))
        # a command
        if v in GREEK:
            return GREEK[v]
        if v in SYMB:
            return SYMB[v]
        if v in WORDFN:
            return v
        if v in IGNORE:
            return ""
        if v in TEXTCMD:
            return self.arg()
        if v == "mathbf" or v == "boldsymbol":
            return "<b>%s</b>" % self.arg()
        if v == "mathcal":
            a = self.raw_arg()
            return CAL.get(a, a)
        if v in ("frac", "tfrac", "dfrac"):
            a, b = self.raw_arg(), self.raw_arg()
            if (a, b) in HALF:
                return HALF[(a, b)]
            na, nb = _Math(a).render(), _Math(b).render()
            wrap = lambda x: x if re.fullmatch(r"[\w.′]+", re.sub(r"<[^>]+>", "", x)) else "(%s)" % x
            return "%s/%s" % (wrap(na), wrap(nb))
        if v == "sqrt":
            a = self.arg()
            return "√" + (a if len(re.sub(r"<[^>]+>", "", a)) == 1 else "(%s)" % a)
        if v in COMBINE:
            a = self.arg()
            plain = re.sub(r"<[^>]+>", "", a)
            if len(plain) >= 1 and not a.startswith("<"):
                return a[0] + COMBINE[v] + a[1:]
            return a + COMBINE[v]
        raise SystemExit("carry: TeX command not handled: \\" + v)

    def render(self):
        out = []
        while self.peek() is not None:
            out.append(self.item())
        return "".join(out)


def tex(s):
    return _Math(s).render()


# ---------------------------------------------------------------- inline Markdown
MATH = re.compile(r"\\\((.+?)\\\)")


def inline(s):
    """One line of Markdown text to HTML: mathematics, bold, italic, code, links."""
    parts = []
    pos = 0
    for m in MATH.finditer(s):
        parts.append(("t", s[pos:m.start()]))
        parts.append(("m", m.group(1)))
        pos = m.end()
    parts.append(("t", s[pos:]))
    out = []
    for kind, txt in parts:
        if kind == "m":
            out.append('<span class="mx m">%s</span>' % tex(txt))
            continue
        t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", txt)
        segs = re.split(r"(`[^`]+`)", t)
        res = []
        for sg in segs:
            if sg.startswith("`") and sg.endswith("`") and len(sg) > 1:
                res.append("<code>%s</code>" % html.escape(sg[1:-1]))
            else:
                res.append(html.escape(sg, quote=False))
        out.append("".join(res))
    h = "".join(out)
    h = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", h)
    h = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", h)
    return h


def split_row(line):
    """Cells of one table row, split at | outside mathematics."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    cells, cur, inmath, i = [], [], False, 0
    while i < len(s):
        if s.startswith("\\(", i):
            inmath = True
            cur.append("\\(")
            i += 2
            continue
        if s.startswith("\\)", i):
            inmath = False
            cur.append("\\)")
            i += 2
            continue
        if s[i] == "|" and not inmath:
            cells.append("".join(cur).strip())
            cur = []
            i += 1
            continue
        cur.append(s[i])
        i += 1
    cells.append("".join(cur).strip())
    return cells


def to_html(key):
    md = extract(key)
    kind = BLOCKS[key][0]
    if kind == "para":
        return "<p>%s</p>" % inline(" ".join(md.split("\n")))
    rows = md.split("\n")
    head = split_row(rows[0])
    body = [split_row(r) for r in rows[2:]]
    out = ['<div class="wrap"><table class="ct">', "<thead><tr>%s</tr></thead>" %
           "".join("<th>%s</th>" % inline(c) for c in head), "<tbody>"]
    for r in body:
        out.append("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r))
    out.append("</tbody></table></div>")
    return "\n".join(out)


def source_words(key):
    """The block's words outside mathematics, as the file has them (Markdown marks and link targets out)."""
    md = extract(key)
    if BLOCKS[key][0] == "table":
        rows = md.split("\n")
        md = "\n".join(" ".join(split_row(r)) for i, r in enumerate(rows) if i != 1)
    t = MATH.sub(" ", md)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = t.replace("**", "").replace("`", "")
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", t)
    return t.split()


def leftover_tex(h):
    """Backslash commands left in a converted block (none expected)."""
    return re.findall(r"\\[A-Za-z]+|\\\(|\\\)", h)
