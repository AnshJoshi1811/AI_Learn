import json, glob, html, os, sys
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
sections = json.load(open(os.path.join(DATA, "sections.json"), encoding="utf-8"))
arts = {}
for f in sorted(glob.glob(os.path.join(DATA, "articles", "s*.json"))):
    arts.update(json.load(open(f, encoding="utf-8")))

e = lambda s: html.escape(str(s or ""), quote=True)

def host(u):
    h = urlparse(u).netloc.lower()
    return h[4:] if h.startswith("www.") else h

out = []
total_articles = 0
for i, s in enumerate(sections, 1):
    sid = s["id"]
    items = arts.get(sid, [])
    total_articles += len(items)
    topics = "".join(f"<li>{e(t)}</li>" for t in s["topics"])
    reads = []
    for j, a in enumerate(items, 1):
        tags = []
        if a.get("medium"):
            tags.append('<span class="tag">Medium</span>')
        else:
            tags.append(f'<span class="tag alt">{e(host(a["url"]))}</span>')
        if a.get("memberOnly"):
            tags.append('<span class="tag lock">Members-only</span>')
        by = f' <span class="by">by {e(a["author"])}</span>' if a.get("author") else ""
        covers = ", ".join(a.get("covers", []))
        reads.append(
            f'<li><label class="chk"><input type="checkbox" data-k="{sid}-r{j}"></label>'
            f'<div><a href="{e(a["url"])}" target="_blank" rel="noopener">{e(a["title"])}</a>{by} {"".join(tags)}'
            f'<p class="why">{e(a.get("why",""))}</p>'
            + (f'<p class="covers">Covers: {e(covers)}</p>' if covers else "")
            + "</div></li>")
    nmain = sum(1 for a in items if not a.get("extra"))
    reads_html = "".join(reads[:nmain]) or '<li class="none">No article found yet.</li>'
    extra_html = "".join(reads[nmain:])
    extra_block = (f'<h4>Extra, for the leftover topics (read only what you need)</h4><ol class="reads extra">{extra_html}</ol>' if extra_html else "")
    know = "".join(
        f'<li><label class="chk"><input type="checkbox" data-k="{sid}-k{k}"></label><span>{e(t)}</span></li>'
        for k, t in enumerate(s["know"], 1))
    out.append(f'''
<section class="sec" id="{sid.lower()}" data-sec="{sid}">
  <header><span class="num">{i}</span><h2>{e(s["title"])}</h2>
    <label class="done"><input type="checkbox" data-k="{sid}-done" class="secdone"> Done</label></header>
  <div class="block"><h3>Topics to cover</h3><ul class="topics">{topics}</ul></div>
  <div class="block"><h3>Read these, in order</h3><ol class="reads">{reads_html}</ol>{extra_block}</div>
  <div class="block"><h3>After this, you should know how to…</h3><ul class="know">{know}</ul></div>
</section>''')

toc = "".join(f'<li><a href="#{s["id"].lower()}" data-toc="{s["id"]}">{e(s["title"])}</a></li>'
              for i, s in enumerate(sections, 1))

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Engineer Reading List</title>
<style>
:root {{ --bg:#fbfaf7; --card:#ffffff; --ink:#1d1d1b; --muted:#6b6a64; --line:#e6e3dc; --accent:#2f6f5e; --tag:#eef4f1; --lock:#fbefe3; --lockink:#8a4b14; }}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{ --bg:#161614; --card:#1f1f1c; --ink:#ecebe6; --muted:#a3a19a; --line:#34332f; --accent:#7cc4ae; --tag:#23302b; --lock:#3a2c1e; --lockink:#f0c08f; }} }}
:root[data-theme="dark"] {{ --bg:#161614; --card:#1f1f1c; --ink:#ecebe6; --muted:#a3a19a; --line:#34332f; --accent:#7cc4ae; --tag:#23302b; --lock:#3a2c1e; --lockink:#f0c08f; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--bg); color:var(--ink); font:16px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif; }}
a {{ color:var(--accent); }}
main {{ max-width:780px; margin:0 auto; padding:32px 16px 80px; }}
h1 {{ font-size:28px; margin:0 0 6px; }}
.lead {{ color:var(--muted); margin:0 0 18px; }}
.how {{ background:var(--card); border:1px solid var(--line); border-radius:10px; padding:14px 18px; margin-bottom:18px; }}
.how ol {{ margin:6px 0 0; padding-left:20px; }}
.bar {{ height:8px; background:var(--line); border-radius:99px; overflow:hidden; margin:6px 0 4px; }}
.bar i {{ display:block; height:100%; width:0; background:var(--accent); transition:width .3s; }}
.prog {{ font-size:14px; color:var(--muted); }}
nav ol {{ columns:2; column-gap:24px; padding-left:20px; margin:14px 0 28px; font-size:15px; }}
nav a {{ color:var(--ink); text-decoration:none; }}
nav a:hover {{ color:var(--accent); text-decoration:underline; }}
nav a.isdone {{ color:var(--muted); text-decoration:line-through; }}
.sec {{ background:var(--card); border:1px solid var(--line); border-radius:12px; padding:18px 20px; margin:0 0 18px; scroll-margin-top:12px; }}
.sec.isdone {{ opacity:.7; }}
.sec header {{ display:flex; align-items:center; gap:12px; }}
.num {{ flex:none; width:30px; height:30px; border-radius:50%; background:var(--accent); color:var(--card); display:grid; place-items:center; font-weight:700; font-size:14px; }}
.sec h2 {{ font-size:20px; margin:0; flex:1; }}
.done {{ font-size:14px; color:var(--muted); white-space:nowrap; cursor:pointer; }}
h3 {{ font-size:13px; text-transform:uppercase; letter-spacing:.06em; color:var(--muted); margin:16px 0 6px; }}
.topics {{ display:flex; flex-wrap:wrap; gap:6px; list-style:none; padding:0; margin:0; }}
.topics li {{ border:1px solid var(--line); border-radius:99px; padding:2px 10px; font-size:14px; }}
.reads, .know {{ list-style:none; padding:0; margin:0; }}
.reads li, .know li {{ display:flex; gap:10px; align-items:flex-start; padding:6px 0; }}
.reads li + li {{ border-top:1px dashed var(--line); }}
.reads a {{ color:var(--accent); font-weight:600; }}
.by {{ color:var(--muted); font-size:14px; }}
.tag {{ display:inline-block; font-size:12px; background:var(--tag); border-radius:4px; padding:0 6px; margin-left:4px; vertical-align:1px; }}
.tag.alt {{ background:var(--line); }}
.tag.lock {{ background:var(--lock); color:var(--lockink); }}
.why {{ margin:2px 0 0; font-size:15px; }}
.covers {{ margin:2px 0 0; font-size:13px; color:var(--muted); }}
.chk {{ padding-top:3px; }}
input[type=checkbox] {{ width:17px; height:17px; accent-color:var(--accent); cursor:pointer; }}
.know li:has(input:checked) span {{ color:var(--muted); text-decoration:line-through; }}
.none {{ color:var(--muted); }}
h4 {{ font-size:14px; font-weight:600; color:var(--muted); margin:14px 0 4px; }}
.reads.extra a {{ font-weight:500; }}
footer {{ color:var(--muted); font-size:14px; margin-top:30px; }}
footer a {{ color:var(--accent); }}
@media (max-width:560px) {{ nav ol {{ columns:1; }} .sec {{ padding:16px; }} }}
</style>
</head>
<body>
<main>
<h1>AI Engineer Reading List</h1>
<p class="lead">The <a href="https://roadmap.sh/ai-engineer" target="_blank" rel="noopener">roadmap.sh AI Engineer</a> topics, in the same order. For each one: what to cover, articles to read (mostly Medium), and what you should be able to do afterwards. Prefer a map? <a href="./">Open the roadmap view</a>.</p>
<div class="how"><strong>How to use it</strong>
<ol><li>Go top to bottom. Read the articles in each section in the order listed.</li>
<li>Check off the "you should know" lines once you could explain them to a friend.</li>
<li>When they're all checked, tick <em>Done</em> and tick the same topics on roadmap.sh.</li></ol>
<div class="bar"><i id="barfill"></i></div><div class="prog" id="prog"></div></div>
<nav><ol>{toc}</ol></nav>
{"".join(out)}
<footer>{total_articles} articles across {len(sections)} sections. Some Medium posts are members-only (marked); Medium lets you read a few of those free each month. Ticks are saved in this browser only.</footer>
</main>
<script>
(function () {{
  var P = "rl:";
  function get(k) {{ try {{ return localStorage.getItem(P + k) === "1"; }} catch (x) {{ return false; }} }}
  function set(k, v) {{ try {{ v ? localStorage.setItem(P + k, "1") : localStorage.removeItem(P + k); }} catch (x) {{}} }}
  var boxes = document.querySelectorAll("input[data-k]");
  function refresh() {{
    var secs = document.querySelectorAll(".sec"), done = 0;
    secs.forEach(function (s) {{
      var d = s.querySelector(".secdone").checked, id = s.getAttribute("data-sec");
      s.classList.toggle("isdone", d); if (d) done++;
      var t = document.querySelector('[data-toc="' + id + '"]'); if (t) t.classList.toggle("isdone", d);
    }});
    var know = document.querySelectorAll(".know input"), kd = 0;
    know.forEach(function (b) {{ if (b.checked) kd++; }});
    document.getElementById("barfill").style.width = (100 * done / secs.length) + "%";
    document.getElementById("prog").textContent = done + " of " + secs.length + " sections done · " + kd + " of " + know.length + " skills checked";
  }}
  boxes.forEach(function (b) {{
    b.checked = get(b.getAttribute("data-k"));
    b.addEventListener("change", function () {{ set(b.getAttribute("data-k"), b.checked); refresh(); }});
  }});
  refresh();
}})();
</script>
</body>
</html>
'''
dest = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "list.html")
open(dest, "w", encoding="utf-8", newline="\n").write(page)
missing = [s["id"] for s in sections if not arts.get(s["id"])]
print("wrote", dest, len(page), "bytes;", total_articles, "articles; sections without articles:", missing)
