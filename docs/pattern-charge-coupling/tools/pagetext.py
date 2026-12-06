# pagetext.py: the text a reader sees on a page, with the elements around every character. Read only.
# Written for Document 3's checks (3 December 2026); copied unchanged otherwise into docs\space-charge-coupling\tools\
# on 6 December 2026 (BUILD, wave 3), where check.py and render.py import it.
# The page is parsed with the standard library's HTMLParser. Left out of the visible text: <script>,
# <style>, <title> (the head's and SVG's) and SVG's <desc>. A block element (p, li, td, div, ...) starts
# and ends a line, as project\tools\check_words.py reads a page. Every run of text keeps the stack of
# open elements (tag, id, classes); a <dd> also keeps the text of the <dt> before it.
# Not a program: imported by the others.
import bisect
import re
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source",
        "track", "wbr"}
BLOCK = {"p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "td", "th", "tr", "div", "dd", "dt", "dl", "pre",
         "figcaption", "figure", "summary", "details", "table", "thead", "tbody", "caption", "section",
         "ul", "ol", "blockquote", "nav", "main", "header", "footer", "article", "aside", "svg", "body",
         "html", "head", "dialog", "form", "fieldset", "legend", "hr", "br", "text"}
SKIP = {"script", "style", "title", "desc"}
IMPLIED = {"li": ({"li"}, {"ul", "ol"}), "dt": ({"dt", "dd"}, {"dl"}), "dd": ({"dt", "dd"}, {"dl"}),
           "tr": ({"tr", "td", "th"}, {"table", "thead", "tbody", "tfoot"}),
           "td": ({"td", "th"}, {"tr", "table"}), "th": ({"td", "th"}, {"tr", "table"})}
P_CLOSERS = {"p", "div", "ul", "ol", "dl", "table", "h1", "h2", "h3", "h4", "h5", "h6", "pre", "section",
             "figure", "blockquote", "nav", "header", "footer", "article", "aside", "details", "form"}


class El:
    __slots__ = ("tag", "id", "cls", "attrs", "after_dt", "n")

    def __init__(self, tag, attrs, n):
        self.tag = tag
        self.attrs = dict(attrs)
        self.id = self.attrs.get("id") or ""
        self.cls = set((self.attrs.get("class") or "").split())
        self.after_dt = None
        self.n = n

    def __repr__(self):
        return "<%s%s%s>" % (self.tag, ("#" + self.id) if self.id else "",
                             "".join("." + c for c in sorted(self.cls)))


class _P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.segs = []          # (text, stack tuple)
        self.last_dt = ""
        self.dt_buf = None
        self.count = 0

    def _nl(self):
        self.segs.append(("\n", tuple(self.stack)))

    def _close_to(self, idx):
        """Close the open elements from the top of the stack down to stack[idx], inclusive."""
        while len(self.stack) > idx:
            el = self.stack.pop()
            if el.tag == "dt" and self.dt_buf is not None:
                self.last_dt = re.sub(r"\s+", " ", "".join(self.dt_buf)).strip()
                self.dt_buf = None
            if el.tag in BLOCK:
                self._nl()

    def _implied_close(self, tag):
        """End tags that HTML lets a page leave out: li, dt, dd, tr, td, th, p."""
        rule = IMPLIED.get(tag)
        if rule:
            closers, bounds = rule
            for i in range(len(self.stack) - 1, -1, -1):
                t = self.stack[i].tag
                if t in bounds:
                    break
                if t in closers:
                    self._close_to(i)
                    break
        if tag in P_CLOSERS and self.stack and self.stack[-1].tag == "p":
            self._close_to(len(self.stack) - 1)

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            if tag in ("br", "hr"):
                self._nl()
            return
        self._implied_close(tag)
        self.count += 1
        el = El(tag, attrs, self.count)
        if tag == "dd":
            el.after_dt = self.last_dt
        if tag in BLOCK:
            self._nl()
        self.stack.append(el)
        if tag == "dt":
            self.dt_buf = []

    def handle_startendtag(self, tag, attrs):
        if tag in ("br", "hr"):
            self._nl()

    def handle_endtag(self, tag):
        idx = None
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i].tag == tag:
                idx = i
                break
        if idx is None:
            return
        self._close_to(idx)

    def handle_data(self, data):
        if any(e.tag in SKIP for e in self.stack):
            return
        self.segs.append((data, tuple(self.stack)))
        if self.dt_buf is not None:
            self.dt_buf.append(data)


class Page:
    """text: the visible text (block elements give line breaks); stack_at(i): the open elements at
    character i; lines(): (start, end, text) of every line."""

    def __init__(self, html_text):
        p = _P()
        p.feed(html_text)
        p.close()
        parts = []
        self.starts = []
        self.stacks = []
        pos = 0
        for t, st in p.segs:
            self.starts.append(pos)
            self.stacks.append(st)
            parts.append(t)
            pos += len(t)
        self.text = "".join(parts)

    def stack_at(self, i):
        k = bisect.bisect_right(self.starts, i) - 1
        return self.stacks[k] if k >= 0 else ()

    def lines(self):
        out = []
        pos = 0
        for ln in self.text.split("\n"):
            out.append((pos, pos + len(ln), ln))
            pos += len(ln) + 1
        return out

    def text_where(self, pred):
        """The visible text of every run whose stack holds an element for which pred is true."""
        out = []
        for k, st in enumerate(self.stacks):
            if any(pred(e) for e in st):
                end = self.starts[k + 1] if k + 1 < len(self.starts) else len(self.text)
                out.append(self.text[self.starts[k]:end])
        return "".join(out)

    def groups(self, pred):
        """The visible text of each element for which pred is true (outermost only), in order."""
        res = {}
        order = []
        for k, st in enumerate(self.stacks):
            el = next((e for e in st if pred(e)), None)
            if el is None:
                continue
            end = self.starts[k + 1] if k + 1 < len(self.starts) else len(self.text)
            if el.n not in res:
                res[el.n] = []
                order.append(el.n)
            res[el.n].append(self.text[self.starts[k]:end])
        return ["".join(res[n]) for n in order]


def nearest_id(stack):
    for e in reversed(stack):
        if e.id:
            return e.id
    return "(no id)"


def words(text):
    return [w for w in text.split() if re.search(r"[0-9A-Za-zÀ-ɏͰ-Ͽ𝓜]", w)]


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def element_html(page, start):
    """The HTML of the element whose start tag begins at index start (nesting of the same tag
    counted)."""
    m = re.match(r"<([A-Za-z][A-Za-z0-9]*)", page[start:])
    if not m:
        return None
    tag = m.group(1).lower()
    depth = 0
    for t in re.finditer(r"<(/?)%s\b[^>]*?(/?)>" % tag, page[start:], flags=re.I):
        if t.group(1):
            depth -= 1
        elif not t.group(2):
            depth += 1
        if depth == 0:
            return page[start:start + t.end()]
    return page[start:]


def element_by_id(page, ident):
    m = re.search(r'<[A-Za-z][A-Za-z0-9]*\b[^>]*\sid="%s"[^>]*>' % re.escape(ident), page)
    if not m:
        return None
    return element_html(page, m.start())
