#!/usr/bin/env python3
"""
md2tex.py - Chuyển giao-trinh.md thành các file chương LaTeX (chapters/*.tex).

Chạy (từ thư mục textbook/latex):
    python md2tex.py                 # đọc ../giao-trinh.md, ghi vào chapters/
    python md2tex.py --src path.md

Quy ước chuyển đổi
  ##  "Chương N. ..."  -> \\chapter   (đánh số tự động, bắt đầu từ 0)
  ##  "Phụ lục X. ..." -> \\chapter   (sau \\appendix, đánh số A, B, ...)
  ##  tiêu đề khác     -> \\chapter*  (không đánh số, có trong mục lục)
  ### "x.y Tên"        -> \\section   (bỏ tiền tố số vì LaTeX tự đánh số)
  ### không có số      -> \\section*
  ```latex             -> công thức display (\\[ ... \\])
  ```python / ```text  -> môi trường lstlisting
Mỗi tệp chương được sinh lại hoàn toàn: đừng sửa tay trong chapters/, hãy sửa
giao-trinh.md rồi chạy lại script (hoặc sửa tay và bỏ qua script này).
"""
import argparse
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

# ----------------------------------------------------------------------------
# Inline
# ----------------------------------------------------------------------------
SPECIAL = {
    "\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
    "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}


def esc(t: str) -> str:
    return "".join(SPECIAL.get(c, c) for c in t)


def esc_code(t: str) -> str:
    out = []
    for c in t:
        out.append(SPECIAL.get(c, c))
        if c in "/-.=,:_":
            out.append(r"\allowbreak{}")
    return "".join(out)


def math_exp(e: str) -> str:
    e = e.strip().replace("−", "-").replace("\\*", "*").replace("\\_", "_")
    if e.startswith("(") and e.endswith(")"):
        e = e[1:-1]
    e = re.sub(r"\bphi\b", r"\\varphi ", e)
    e = e.replace("*", r"{*}")
    return e


def math_base(b: str) -> str:
    b = b.strip()
    m = re.fullmatch(r"Z\\_(\w+)", b)
    if m:
        return r"\mathbb{Z}_{%s}" % m.group(1)
    if b == "{0,1}":
        return r"\{0,1\}"
    return b.replace("\\_", "_").replace("−", "-")


SUP_RE = re.compile(
    r"(?P<base>\{0,1\}|Z\\_\w+|[A-Za-z0-9]+|\))"
    r"\^"
    r"(?P<exp>\([^()]*\)|\\\*|[-−]?[A-Za-z0-9]+)"
)
ZN_RE = re.compile(r"\bZ\\_(\w+)")


def inline(text: str) -> str:
    """Markdown inline -> LaTeX."""
    store = []

    def keep(s):
        store.append(s)
        return "\x00%d\x00" % (len(store) - 1)

    # 1) code spans
    text = re.sub(r"`([^`]+)`", lambda m: keep(r"\texttt{%s}" % esc_code(m.group(1))), text)

    # 1b) chuỗi hex dài -> cho phép ngắt dòng
    text = re.sub(r"(?<![\w])[0-9a-fA-F]{24,}(?![\w])",
                  lambda m: keep(r"\texttt{%s}" % r"\allowbreak{}".join(
                      m.group(0)[k:k + 8] for k in range(0, len(m.group(0)), 8))), text)

    # 2) links
    def link(m):
        url = m.group(2).replace("%", r"\%").replace("#", r"\#")
        return keep(r"\href{%s}{%s}" % (url, esc(m.group(1))))
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, text)

    # 3) bold / italic (escaped \* is not emphasis)
    text = text.replace("\\*", "\x01")
    text = re.sub(r"\*\*(.+?)\*\*", lambda m: keep(r"\textbf{%s}" % inline_plain(m.group(1))), text)
    text = re.sub(r"(?<![\w*])\*(?!\s)([^*\n]+?)(?<!\s)\*(?![\w*])",
                  lambda m: keep(r"\emph{%s}" % inline_plain(m.group(1))), text)
    text = text.replace("\x01", "\\*")

    return restore(inline_plain(text), store)


def restore(text, store):
    while "\x00" in text:
        text = re.sub(r"\x00(\d+)\x00", lambda m: store[int(m.group(1))], text)
    return text


def inline_plain(text: str) -> str:
    """Math heuristics + escaping, with placeholders already in text left alone."""
    math = []

    def keepm(s):
        math.append(s)
        return "\x02%d\x02" % (len(math) - 1)

    text = SUP_RE.sub(
        lambda m: keepm("$%s^{%s}$" % (math_base(m.group("base")), math_exp(m.group("exp")))), text)
    text = ZN_RE.sub(lambda m: keepm(r"$\mathbb{Z}_{%s}$" % m.group(1)), text)
    text = re.sub(r"\bphi\b", lambda m: keepm(r"$\varphi$"), text)
    text = text.replace("\\_", "\x03").replace("\\*", "\x04")
    # escape everything except our placeholders
    parts = re.split(r"(\x00\d+\x00|\x02\d+\x02)", text)
    out = []
    for p in parts:
        if re.fullmatch(r"\x00\d+\x00|\x02\d+\x02", p):
            out.append(p)
        else:
            out.append(esc(p).replace("\x03", r"\_").replace("\x04", "*"))
    text = "".join(out)
    text = re.sub(r"\x02(\d+)\x02", lambda m: math[int(m.group(1))], text)
    return text


# ----------------------------------------------------------------------------
# Blocks
# ----------------------------------------------------------------------------
def convert_table(rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    header, body = cells[0], [r for r in cells[2:]]
    n = len(header)
    # relative widths from content length (clamped)
    lens = []
    for j in range(n):
        col = [len(header[j])] + [len(r[j]) if j < len(r) else 0 for r in body]
        lens.append(min(max(max(col) ** 0.8, 8), 40))
    tot = sum(lens)
    spec = "".join(
        r">{\raggedright\arraybackslash}p{%.4f\dimexpr\linewidth-%d\tabcolsep\relax}" % (
            lens[j] / tot, 2 * n)
        for j in range(n)
    )
    out = [r"{\small\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.25}",
           r"\begin{longtable}{%s}" % spec,
           r"\toprule",
           " & ".join(r"\textbf{%s}" % inline(h) for h in header) + r" \\",
           r"\midrule\endfirsthead",
           r"\toprule",
           " & ".join(r"\textbf{%s}" % inline(h) for h in header) + r" \\",
           r"\midrule\endhead",
           r"\bottomrule\endlastfoot"]
    for r in body:
        r = r + [""] * (n - len(r))
        out.append(" & ".join(inline(c) for c in r[:n]) + r" \\")
    out += [r"\end{longtable}}", ""]
    return "\n".join(out)


LIST_RE = re.compile(r"^(\s*)(-|\d+\.)\s+(.*)$")


def convert_list(lines):
    """Flat list (optionally with continuation lines)."""
    items = []  # (kind, text)
    for ln in lines:
        m = LIST_RE.match(ln)
        if m:
            items.append([("enumerate" if m.group(2)[0].isdigit() else "itemize"), m.group(3)])
        else:
            items[-1][1] += " " + ln.strip()
    out = []
    cur = None
    for kind, text in items:
        if kind != cur:
            if cur:
                out.append(r"\end{%s}" % cur)
            out.append(r"\begin{%s}" % kind)
            cur = kind
        out.append(r"  \item " + inline(text))
    out.append(r"\end{%s}" % cur)
    return "\n".join(out) + "\n"


def convert_math(src: str) -> str:
    return "\\[\n" + src.strip() + "\n\\]\n"


CODE_WIDTH = 66  # số ký tự tối đa mỗi dòng code (đo cho 13pt, Consolas); dòng dài tự ngắt


def wrap_code(code: str) -> str:
    out = []
    for ln in code.rstrip("\n").split("\n"):
        ln = ln.rstrip().replace("\t", "    ")
        indent = len(ln) - len(ln.lstrip(" "))
        first = True
        while len(ln) > CODE_WIDTH:
            cut = ln.rfind(" ", indent + 8, CODE_WIDTH)
            if cut <= indent:
                cut = CODE_WIDTH
            out.append(ln[:cut])
            ln = " " * (indent + 4) + "› " + ln[cut:].lstrip(" ")
            first = False
        out.append(ln)
    return "\n".join(out)


def convert_code(lang: str, code: str) -> str:
    assert "\\end{Verbatim}" not in code
    return "\\begin{Verbatim}\n%s\n\\end{Verbatim}\n" % wrap_code(code)


NUM_PREFIX = re.compile(r"^(?:\d+|[A-Z])\.\d+\.?\s+")


def heading(level, title, state):
    """Return LaTeX for a heading and update state."""
    if level == 2:
        m = re.match(r"^Chương\s+(\d+)\.\s*(.*)$", title)
        if m:
            state["starred"] = False
            state["main"] = True
            return "\\chapter{%s}\n" % inline(m.group(2))
        m = re.match(r"^Phụ lục\s+([A-Z])\.\s*(.*)$", title)
        if m:
            pre = ""
            if not state["appendix"]:
                pre = "\\appendix\n"
                state["appendix"] = True
            state["starred"] = False
            return pre + "\\chapter{%s}\n" % inline(m.group(2))
        state["starred"] = True
        state["main"] = True
        return "\\chapter*{%s}\n\\addcontentsline{toc}{chapter}{%s}\n\\markboth{%s}{%s}\n" % (
            inline(title), inline(title), inline(title), inline(title))
    if level == 3:
        if state["starred"] or not NUM_PREFIX.match(title):
            t = NUM_PREFIX.sub("", title)
            return "\\section*{%s}\n\\addcontentsline{toc}{section}{%s}\n" % (inline(t), inline(t))
        return "\\section{%s}\n" % inline(NUM_PREFIX.sub("", title))
    return "\\subsection*{%s}\n" % inline(title)


def convert(md: str):
    lines = md.split("\n")
    state = {"main": False, "appendix": False, "starred": True}
    chunks = []          # (filename, text)
    cur_name, cur = "ch_roadmap", []
    i = 0
    para = []

    def flush_para():
        nonlocal para
        if para:
            cur.append(inline(" ".join(s.strip() for s in para)) + "\n")
            para = []

    def new_chapter(name):
        nonlocal cur_name, cur
        chunks.append((cur_name, "".join(cur)))
        cur_name, cur = name, []

    chap_counter = 0
    while i < len(lines):
        ln = lines[i]
        # fenced code
        m = re.match(r"^```(\w*)\s*$", ln)
        if m:
            flush_para()
            lang = m.group(1)
            j = i + 1
            while not lines[j].startswith("```"):
                j += 1
            body = "\n".join(lines[i + 1:j])
            cur.append(convert_math(body) if lang == "latex" else convert_code(lang, body))
            i = j + 1
            continue
        # headings
        m = re.match(r"^(#{1,6})\s+(.*)$", ln)
        if m:
            flush_para()
            lvl, title = len(m.group(1)), m.group(2).strip()
            if lvl == 1:
                i += 1
                continue
            if lvl == 2:
                chap_counter += 1
                slug = re.sub(r"[^a-z0-9]+", "_", re.sub(r"[ĐđÀ-ỹ]", lambda c: strip_vn(c.group(0)), title).lower()).strip("_")
                mm = re.match(r"^Chương\s+(\d+)", title)
                mp = re.match(r"^Phụ lục\s+([A-Z])", title)
                name = ("ch%02d" % int(mm.group(1))) if mm else ("app_%s" % mp.group(1).lower()) if mp else "x_" + slug[:30]
                new_chapter(name)
            cur.append(heading(lvl, title, state))
            i += 1
            continue
        # table
        if ln.startswith("|"):
            flush_para()
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            cur.append(convert_table(lines[i:j]))
            i = j
            continue
        # list
        if LIST_RE.match(ln) and not ln.startswith(" "):
            flush_para()
            j = i
            block = []
            while j < len(lines) and lines[j].strip() and (LIST_RE.match(lines[j]) or lines[j].startswith(" ")):
                block.append(lines[j])
                j += 1
            cur.append(convert_list(block))
            i = j
            continue
        # blank
        if not ln.strip():
            flush_para()
            i += 1
            continue
        # metadata line right after title
        if re.match(r"^[A-Z][a-z]{2} \d+, \d{4} ·", ln):
            i += 1
            continue
        para.append(ln)
        i += 1
    flush_para()
    chunks.append((cur_name, "".join(cur)))
    return [(n, t) for n, t in chunks if t.strip()]


def strip_vn(c):
    import unicodedata
    if c in "Đđ":
        return "d"
    return unicodedata.normalize("NFD", c)[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=str(HERE.parent / "giao-trinh.md"))
    ap.add_argument("--out", default=str(HERE / "chapters"))
    a = ap.parse_args()
    import unicodedata
    # NFC: chữ có dấu thành 1 ký tự dựng sẵn (listings xử lý sai dấu rời)
    md = unicodedata.normalize("NFC", Path(a.src).read_text(encoding="utf-8"))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.tex"):
        old.unlink()
    names = []
    for name, text in convert(md):
        (out / (name + ".tex")).write_text(text, encoding="utf-8", newline="\n")
        names.append(name)
    # listings + XeLaTeX: ký tự không phải ASCII trong code phải khai báo qua literate,
    # nếu không chúng bị đặt lệch chỗ (vd. "Vậy" -> "Vy" + ậ ở cuối dòng).
    (out / "_list.tex").write_text(
        "".join("\\input{chapters/%s}\n" % n for n in names), encoding="utf-8", newline="\n")
    print("Da tao %d file chuong:" % len(names), ", ".join(names))


if __name__ == "__main__":
    main()
