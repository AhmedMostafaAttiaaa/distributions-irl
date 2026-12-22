"""Make the lesson navigation consistent: every page gets a Glossary link and prev/next links run through the whole book.

Run from the repository root:  python tools/link_book.py   (safe to run again)
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
ORDER = ["0a", "00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13"]
mods = {}
for d in ROOT.glob("module_*"):
    mods[d.name.split("_")[1]] = sorted((d / "html").glob("*.html"))
book = [p for k in ORDER for p in mods.get(k, [])]
changed = 0
for i, p in enumerate(book):
    s = old = p.read_text(encoding="utf-8")
    if "glossary.html" not in s:
        s = s.replace('<a href="../../index.html">Book index</a>',
                      '<a href="../../index.html">Book index</a>\n  <a href="../../glossary.html">Glossary</a>', 1)
    m = re.search(r"<nav class=\"topnav\">(.*?)</nav>", s, re.S)
    nav = m.group(1)
    new = nav
    if i > 0 and 'id="prevLink"' not in nav:
        prev = book[i - 1]
        rel = "../../" + prev.parent.parent.name + "/html/" + prev.name if prev.parent != p.parent else prev.name
        new = re.sub(r'<a class="disabled" href="#">(&larr; Previous lesson)</a>', f'<a href="{rel}">\\1</a>', new)
    if i < len(book) - 1 and 'id="nextLink"' not in nav:
        nxt = book[i + 1]
        rel = "../../" + nxt.parent.parent.name + "/html/" + nxt.name if nxt.parent != p.parent else nxt.name
        new = re.sub(r'<a class="disabled" href="#">(Next lesson &rarr;)</a>', f'<a href="{rel}">\\1</a>', new)
    s = s.replace(nav, new, 1)
    if s != old:
        p.write_text(s, encoding="utf-8", newline=""); changed += 1
print(len(book), "pages,", changed, "changed")
