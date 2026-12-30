"""Builds index.html from README.md. Needs: pip install markdown. Run: python3 build.py"""
import html, json, re
from pathlib import Path
import markdown

HERE = Path(__file__).resolve().parent
src = (HERE / "README.md").read_text(encoding="utf-8")
esc = html.escape


def md(t):
    out = markdown.markdown(t, extensions=["tables", "sane_lists"], tab_length=3)
    out = re.sub(r'<a href="(https?:)', r'<a target="_blank" rel="noopener" href="\1', out)
    return re.sub(r"<table>.*?</table>", lambda m: table(m[0]), out, flags=re.S)


def table(t):
    """Label every cell so wide tables can stack on a phone."""
    heads = [re.sub("<.*?>", "", h).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", t, re.S)]
    def row(m):
        i = iter(heads)
        return re.sub(r"<td[^>]*>", lambda _: f'<td data-l="{esc(html.unescape(next(i)), True)}">', m[0])
    t = re.sub(r"<tr>.*?</tr>", row, t, flags=re.S)
    if len(heads) > 2:
        t = re.sub(r"(<td[^>]*>)(.+?)</td>", r"\1<div>\2</div></td>", t, flags=re.S)
    return t.replace("<table>", f'<table class="{"wide" if len(heads) > 2 else "two"}">')


def inline(t):
    return re.sub(r"^<p>|</p>$", "", md(t))


def formula(t):
    t = re.sub(r"\\text\{(.*?)\}", r"\1", t)
    t = t.replace(r"\max", "max").replace(r"\times", "×").replace(" - ", " − ")
    return "".join(f"<p class=f>{esc(x.strip())}</p>" for x in t.split(r"\qquad"))


parts = re.split(r"^## (.+)$", src, flags=re.M)
intro = parts[0].strip().split("\n\n")[-1]
secs = dict(zip(parts[1::2], parts[2::2]))
key_src = secs["Quiz answer keys"]

keys = {}
for name, body in re.findall(r"^\*\*(Quiz \d|Capstone quiz)[^\n]*\*\*\n\n((?:\|.*\n?)+)", key_src, re.M):
    rows = re.findall(r"^\| (\d+) \| ([A-D]) \| (.*?) \|$", body, re.M)
    keys["c" if name[0] == "C" else name[-1]] = {int(n): (a, w) for n, a, w in rows}

quizzes = {}


def quiz(qid, title, note, body):
    items = re.split(r"^(\d+)\. ", body.strip(), flags=re.M)[1:]
    need = int(re.search(r"pass mark (\d+)/", note)[1])
    out = [f'<form class="quiz" data-q="{qid}" novalidate>']
    ans = []
    for n, blk in zip(items[::2], items[1::2]):
        q, *_ = blk.split("\n")
        opts = re.findall(r"^\s+- ([A-D])\) (.+)$", blk, re.M)
        a, why = keys[qid][int(n)]
        assert len(opts) == 4 and a in dict(opts), (qid, n)
        ans.append(a)
        out.append(f'<fieldset><legend><b>{n}.</b> {inline(q)}</legend>')
        for k, t in opts:
            out.append(f'<label><input type="radio" name="{qid}-{n}" value="{k}"><span>{k}</span><em>{inline(t)}</em></label>')
        out.append(f'<p class="why" hidden>{inline(why)}</p></fieldset>')
    assert len(ans) == len(keys[qid]) == int(re.search(r"(\d+) questions", note)[1]), qid
    quizzes[qid] = {"a": "".join(ans), "pass": need}
    out.append('<p class="res" role="status"></p><div class="row"><button class="main">Check answers</button>'
               '<button type="button" class="plain again" hidden>Try again</button></div></form>')
    return "".join(out)


def render(body, vid):
    """Turn a section into HTML. Returns (html, [(anchor, label)])."""
    jumps, out, buf = [], [], []
    def flush():
        if buf:
            out.append(md("\n\n".join(buf)))
            buf.clear()
    m = re.search(r"^\*\*(Quiz (\d)|Capstone quiz)\*\* (.+)$", body, re.M) if vid[0] == "m" else None
    tail = ""
    if m:
        qid = m[2] or "c"
        note = m[3].replace("; answers in the Quiz answer keys section", "")
        note = re.sub(r"^\((.*?)\)\.? ?", lambda x: x[1] + ". ", note).strip()
        note = note[0].upper() + note[1:]
        tail = (f'<h3 id="{vid}-quiz">{m[1]}</h3><p class="note">{inline(note)}</p>'
                + quiz(qid, m[1], m[3], body[m.end():]))
        body = body[:m.start()]
    for b in re.split(r"\n\n+", body.strip()):
        h = re.match(r"^\*\*([^*]+)\*\*(?: \((.+)\))?$", b)
        if b.startswith("```math"):
            flush()
            out.append(formula(b.split("\n")[1]))
        elif b.startswith("- [ ] "):
            flush()
            out.append('<ul class="ck">' + "".join(
                f'<li><label><input type="checkbox" data-c="{i}"><span>{inline(x)}</span></label></li>'
                for i, x in enumerate(re.findall(r"^- \[ \] (.+)$", b, re.M))) + "</ul>")
        elif h:
            flush()
            a = f"{vid}-{len(jumps) + 1}"
            out.append(f'<h3 id="{a}">{inline(h[1])}</h3>' + (f'<p class="note">{inline(h[2])}</p>' if h[2] else ""))
            jumps.append((a, re.split(r"[:,(]", h[1])[0].strip()))
        else:
            buf.append(b)
    flush()
    if tail:
        out.append(tail)
        jumps.append((f"{vid}-quiz", "Quiz"))
    return "".join(out), jumps


def jumpbar(j):
    return '<nav class="jump" aria-label="On this page">' + "".join(f'<a href="#{a}">{esc(l)}</a>' for a, l in j) + "</nav>"


views, mods = [], []
for name, body in secs.items():
    m = re.match(r"Module (\d): (.+) \((Weeks? [\d-]+)\)", name)
    if m:
        mods.append((m[1], m[2], m[3].replace("-", " to "), body))

how = secs["How this program works"]
goals = {r[1]: r[2] for r in re.findall(r"^\| ([\d-]+) \| (\d)\. .*? \| (.+?) \|$", how, re.M)}
assert len(mods) == len(goals) == 7
plan = "".join(
    f'<li><a href="#m{n}"><span class="wk">{w}</span><strong>{esc(t)}</strong><span class="g">{inline(goals[n])}</span>'
    f'<span class="sc" data-s="{n if n != "7" else "c"}"></span></a></li>' for n, t, w, _ in mods)
how = re.sub(r"\*\*The 12-week map\*\*\n\n(?:\|.*\n)+", "@@PLAN@@\n", how)
how_html, _ = render(how, "home")
reality, rest = re.split(r"<p>@@PLAN@@</p>", how_html)
views.append(f'<section class="v" id="home"><header><h1>Options Trading Mastery<span>Indian markets training program</span></h1>'
             f'<p>{inline(intro)}</p></header><h2>The 12-week map</h2><ol class="plan">{plan}</ol>{reality}{rest}</section>')

for i, (n, t, w, body) in enumerate(mods):
    h, j = render(body, "m" + n)
    prev = f'<a href="#m{mods[i-1][0]}"><small>Previous</small>{esc(mods[i-1][1])}</a>' if i else '<a href="#home"><small>Back to</small>The 12-week map</a>'
    nxt = f'<a href="#m{mods[i+1][0]}"><small>Next</small>{esc(mods[i+1][1])}</a>' if i < 6 else '<a href="#answers"><small>Next</small>Quiz answers</a>'
    lead, _, more = h.partition("</p>")
    views.append(f'<section class="v" id="m{n}"><header><h1>{esc(t)}<span>Module {n}, {w[0].lower() + w[1:]}</span></h1>{lead}</p></header>'
                 f'{jumpbar(j)}{more}<nav class="pn" aria-label="Modules">{prev}{nxt}</nav></section>')

# Answer keys: each key folds, so opening the page does not give answers away.
first, *blocks = re.split(r"^(?=\*\*[^*\n]+\*\*$)", key_src, flags=re.M)
ah = md(first)
for b in blocks:
    head, _, body = b.partition("\n")
    ah += f'<details><summary>{esc(head.strip("*"))}</summary>{md(body.strip())}</details>'
views.append(f'<section class="v" id="answers"><header><h1>Quiz answers</h1></header>{ah}</section>')
rh, rj = render(secs["Resource library and sources"], "res")
views.append(f'<section class="v" id="sources"><header><h1>Resource library and sources</h1></header>{rh}</section>')

page = (HERE / "template.html").read_text(encoding="utf-8")
page = page.replace("{{VIEWS}}", "\n".join(views)).replace("{{QUIZZES}}", json.dumps(quizzes))
(HERE / "index.html").write_text(page, encoding="utf-8")
print("Built index.html:", len(views), "views,", sum(len(q["a"]) for q in quizzes.values()), "questions")
