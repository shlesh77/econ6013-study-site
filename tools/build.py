#!/usr/bin/env python3
"""Build the ECON 6013 study site.

Reads content/*.md (one file per topic) and writes:
  - topics/<slug>.html   one page per topic
  - index.html           course home page with the topic list

Only the Python standard library is used. Run from anywhere:
  python3 tools/build.py
"""
import glob
import html
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CONTENT = os.path.join(ROOT, "content")
TOPICS = os.path.join(ROOT, "topics")

# Block type -> (visible label, CSS class)
BLOCKS = {
    "theorem": ("Theorem / Key Result", "theorem"),
    "assumption": ("Assumption", "assumption"),
    "example": ("Example", "example"),
    "ws": ("Worksheet", "ws"),
    "mid": ("Midterm", "mid"),
    "ps": ("Assignment / Problem Set", "ps"),
    "review": ("Review needed", "review"),
}

SOLUTION_LABEL = "Solution"
GENERATED_LABEL = "Worked solution (generated, please check)"


def parse_front_matter(lines):
    meta = {}
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing front matter")
    i = 1
    while i < len(lines) and lines[i].strip() != "---":
        if ":" in lines[i]:
            k, v = lines[i].split(":", 1)
            meta[k.strip()] = v.strip()
        i += 1
    return meta, lines[i + 1:]


def fmt_inline(text):
    """Escape text, keep $...$ math untouched, and render **bold**.

    A backslash-dollar (\\$) is a literal dollar sign, for money amounts.
    """
    text = text.replace("\\$", "\x00")
    parts = re.split(r"(\$\$.*?\$\$|\$[^$\n]+?\$)", text)
    out = []
    for idx, part in enumerate(parts):
        if idx % 2 == 1:  # math segment: MathJax reads \$ as a literal dollar sign
            out.append(html.escape(part, quote=False).replace("\x00", "\\$"))
        else:
            s = html.escape(part, quote=False).replace("\x00", "&#36;")
            s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
            s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
            s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', s)
            out.append(s)
    return "".join(out)


def slugify(text):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s or "section"


def render_body(lines):
    """Convert the markdown-like body (no blocks) to HTML."""
    out = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1
            continue
        if s.startswith("### "):
            out.append(f"<h3 id=\"{slugify(s[4:])}\">{fmt_inline(s[4:])}</h3>")
            i += 1
            continue
        if s.startswith("## "):
            out.append(f"<h2 id=\"{slugify(s[3:])}\">{fmt_inline(s[3:])}</h2>")
            i += 1
            continue
        if s == "$$" or s.startswith("$$"):
            # display math: either one line "$$ ... $$" or a multi-line block
            if s.count("$$") >= 2 and s.endswith("$$") and len(s) > 4:
                out.append(f"<div class=\"math-block\" tabindex=\"0\">{html.escape(s, quote=False)}</div>")
                i += 1
                continue
            buf = [s]
            i += 1
            while i < n and not lines[i].strip().endswith("$$"):
                buf.append(lines[i].rstrip())
                i += 1
            if i < n:
                buf.append(lines[i].strip())
                i += 1
            out.append("<div class=\"math-block\" tabindex=\"0\">" + html.escape("\n".join(buf), quote=False) + "</div>")
            continue
        if s.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            header = [c.strip() for c in rows[0].strip("|").split("|")]
            body_rows = []
            for r in rows[2:]:
                body_rows.append([c.strip() for c in r.strip("|").split("|")])
            t = ["<div class=\"table-wrap\" tabindex=\"0\"><table>", "<thead><tr>"]
            t += [f"<th>{fmt_inline(c)}</th>" for c in header]
            t += ["</tr></thead>", "<tbody>"]
            for r in body_rows:
                t.append("<tr>" + "".join(f"<td>{fmt_inline(c)}</td>" for c in r) + "</tr>")
            t += ["</tbody></table></div>"]
            out.append("".join(t))
            continue
        if s.startswith("- "):
            items = []
            while i < n and lines[i].strip().startswith("- "):
                items.append(f"<li>{fmt_inline(lines[i].strip()[2:])}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        if re.match(r"^\d+\. ", s):
            items = []
            while i < n and re.match(r"^\d+\. ", lines[i].strip()):
                item_text = re.sub(r"^\d+\. ", "", lines[i].strip())
                items.append(f"<li>{fmt_inline(item_text)}</li>")
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue
        # paragraph: gather until blank line or a structural line
        buf = [s]
        i += 1
        while i < n:
            t = lines[i].strip()
            if not t or t.startswith(("#", "- ", "|", "$$", ":::")) or re.match(r"^\d+\. ", t):
                break
            buf.append(t)
            i += 1
        out.append("<p>" + fmt_inline(" ".join(buf)) + "</p>")
    return "\n".join(out)


def render_block(kind, title, body_lines):
    label, css = BLOCKS[kind]
    head = f"<div class=\"block block-{css}\"><div class=\"block-head\"><span class=\"tag tag-{css}\">{html.escape(label)}</span>"
    if title:
        head += f" <span class=\"block-title\">{fmt_inline(title)}</span>"
    head += "</div>"
    # split question and solution parts on the solution marker
    sol_idx = None
    generated = False
    for idx, l in enumerate(body_lines):
        t = l.strip()
        if t.startswith("---solution"):
            sol_idx = idx
            generated = "generated" in t
            break
    if sol_idx is None:
        return head + render_body(body_lines) + "</div>"
    q_part = body_lines[:sol_idx]
    s_part = body_lines[sol_idx + 1:]
    out = [head, "<div class=\"block-question\">", "<p class=\"part-label\">Question</p>", render_body(q_part), "</div>"]
    s_label = GENERATED_LABEL if generated else SOLUTION_LABEL
    out.append(f"<div class=\"solution\"><p class=\"solution-label\"><span class=\"tag tag-solution\">{html.escape(s_label)}</span></p>")
    out.append(render_body(s_part))
    out.append("</div></div>")
    return "".join(out)


def render_topic_body(lines):
    """Split body into normal text and :::blocks, render each piece."""
    out = []
    buf = []
    i = 0
    toc = []
    n = len(lines)
    while i < n:
        line = lines[i]
        s = line.strip()
        if s.startswith(":::") and s != ":::":
            m = re.match(r"^:::(\w+)\s*\|?\s*(.*)$", s)
            if not m or m.group(1) not in BLOCKS:
                raise ValueError(f"unknown block: {s}")
            out.append(render_body(buf))
            buf = []
            kind, title = m.group(1), m.group(2).strip()
            body = []
            i += 1
            while i < n and lines[i].strip() != ":::":
                body.append(lines[i])
                i += 1
            if i >= n:
                raise ValueError(f"unclosed block {kind} {title}")
            out.append(render_block(kind, title, body))
            i += 1
            continue
        if s.startswith("## "):
            toc.append((slugify(s[3:]), s[3:]))
        buf.append(line)
        i += 1
    out.append(render_body(buf))
    return "\n".join(out), toc


PAGE_HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | ECON 6013 Study Guide</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="{root}assets/style.css">
<script>
window.MathJax = {{
  tex: {{ inlineMath: [['$', '$'], ['\\\\(', '\\\\)']], displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']] }},
  chtml: {{ scale: 1, displayAlign: "left", displayIndent: "0" }},
  options: {{ skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code'] }}
}};
</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
<script defer src="{root}assets/main.js"></script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{root}index.html">ECON 6013 Study Guide</a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      <a href="{root}index.html">Home</a>
      <a href="{root}index.html#topics">All topics</a>
    </nav>
  </div>
</header>
"""

PAGE_FOOT = """
<footer class="site-footer">
  <div class="wrap">
    <p><a href="{root}index.html">Back to course home</a> &middot; <a href="{root}index.html#topics">Back to topic list</a></p>
    <p class="small">Built from ECON 6013 (Fall 2026) course files. Study aid only; the lecture notes, exams and problem sets are the official sources.</p>
  </div>
</footer>
</body>
</html>
"""


def load_topics():
    topics = []
    for path in sorted(glob.glob(os.path.join(CONTENT, "*.md"))):
        with open(path, encoding="utf-8") as f:
            lines = f.read().split("\n")
        meta, body = parse_front_matter(lines)
        meta["file"] = os.path.basename(path)
        meta["order"] = float(meta.get("order", "999"))
        meta["body"] = body
        topics.append(meta)
    topics.sort(key=lambda t: t["order"])
    return topics


def build_topic(t, prev_t, next_t):
    root = "../"
    body_html, toc = render_topic_body(t["body"])
    desc = html.escape(t.get("summary", t["title"]), quote=True)
    parts = [PAGE_HEAD.format(title=html.escape(t["title"]), desc=desc, root=root)]
    parts.append('<main id="main" class="wrap topic">')
    parts.append(f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{root}index.html">Home</a> &rsaquo; <a href="{root}index.html#topics">Topics</a> &rsaquo; <span>{html.escape(t["group"])}</span></nav>')
    parts.append(f'<p class="kicker">{html.escape(t["group"])} &middot; {html.escape(t.get("lecture", ""))}</p>')
    parts.append(f'<h1>{html.escape(t["title"])}</h1>')
    if t.get("summary"):
        parts.append(f'<p class="in-short"><strong>In short:</strong> {html.escape(t["summary"])}</p>')
    if toc:
        parts.append('<nav class="on-page" aria-label="On this page"><p><strong>On this page</strong></p><ul>')
        parts += [f'<li><a href="#{sid}">{html.escape(stext)}</a></li>' for sid, stext in toc]
        parts.append("</ul></nav>")
    parts.append(body_html)
    if t.get("sources"):
        parts.append(f'<details class="sources"><summary>Sources for this page</summary><p>{fmt_inline(t["sources"])}</p></details>')
    parts.append('<nav class="pager" aria-label="Previous and next topic">')
    if prev_t:
        parts.append(f'<a class="prev" href="{prev_t["slug"]}.html"><span class="small">&larr; Previous</span><br>{html.escape(prev_t["title"])}</a>')
    else:
        parts.append('<span></span>')
    parts.append(f'<a class="all" href="{root}index.html#topics">Back to topic list</a>')
    if next_t:
        parts.append(f'<a class="next" href="{next_t["slug"]}.html"><span class="small">Next &rarr;</span><br>{html.escape(next_t["title"])}</a>')
    else:
        parts.append('<span></span>')
    parts.append("</nav>")
    parts.append("</main>")
    parts.append(PAGE_FOOT.format(root=root))
    return "".join(parts)


def build_index(topics, home_html):
    groups = []
    for t in topics:
        if t["group"] not in groups:
            groups.append(t["group"])
    parts = [PAGE_HEAD.format(title="ECON 6013 Microeconomic Theory I: Study Guide", desc="Topic-by-topic study guide for ECON 6013 Microeconomic Theory I, with worksheets, midterms, and problem sets.", root="")]
    parts.append('<main id="main" class="wrap">')
    parts.append(home_html)
    parts.append('<section id="topics" aria-labelledby="topics-h">')
    parts.append('<h2 id="topics-h">Topic list</h2>')
    parts.append('<p>Topics follow the order of the lectures. Each topic page includes the explanation, theorems, assumptions, examples, and the related worksheet, midterm, and problem-set questions with solutions.</p>')
    for g in groups:
        parts.append(f'<h3 class="group-h">{html.escape(g)}</h3><ol class="topic-list">')
        for t in topics:
            if t["group"] != g:
                continue
            parts.append(f'<li><a href="topics/{t["slug"]}.html">{html.escape(t["title"])}</a>'
                         f'<span class="small"> &middot; {html.escape(t.get("lecture", ""))}</span>'
                         + (f'<br><span class="small">{html.escape(t["summary"])}</span>' if t.get("summary") else "")
                         + "</li>")
        parts.append("</ol>")
    parts.append("</section></main>")
    parts.append(PAGE_FOOT.format(root=""))
    return "".join(parts)


def main():
    topics = load_topics()
    os.makedirs(TOPICS, exist_ok=True)
    for t in topics:
        if "slug" not in t:
            sys.exit(f"{t['file']} has no slug")
    for idx, t in enumerate(topics):
        prev_t = topics[idx - 1] if idx > 0 else None
        next_t = topics[idx + 1] if idx + 1 < len(topics) else None
        with open(os.path.join(TOPICS, f"{t['slug']}.html"), "w", encoding="utf-8") as f:
            f.write(build_topic(t, prev_t, next_t))
    home_path = os.path.join(CONTENT, "home.html")
    home_html = open(home_path, encoding="utf-8").read() if os.path.exists(home_path) else ""
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(build_index(topics, home_html))
    print(f"built {len(topics)} topic pages + index.html")


if __name__ == "__main__":
    main()
