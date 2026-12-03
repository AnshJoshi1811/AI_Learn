import json, glob, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
sections = json.load(open(os.path.join(DATA, "sections.json"), encoding="utf-8"))
arts = {}
for f in sorted(glob.glob(os.path.join(DATA, "articles", "s*.json"))):
    arts.update(json.load(open(f, encoding="utf-8")))

data = []
for s in sections:
    items = arts.get(s["id"], [])
    data.append({
        "id": s["id"], "title": s["title"], "topics": s["topics"], "know": s["know"],
        "reads": [{"t": a["title"], "a": a.get("author", ""), "u": a["url"], "m": bool(a.get("medium")),
                   "p": bool(a.get("memberOnly")), "x": bool(a.get("extra")), "w": a.get("why", ""),
                   "c": a.get("covers", [])} for a in items],
    })
blob = json.dumps(data, ensure_ascii=True).replace("</", "<\\/")

page = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Engineer Roadmap Reads</title>
<style>
:root {
  --bg:#fbfaf7; --ink:#1d1d1b; --muted:#6b6a64; --line:#e3dfd6; --panel:#ffffff;
  --sec:#ffd84d; --secink:#1d1d1b; --top:#fff3c4; --border:#1d1d1b;
  --spine:#3b6fd8; --dash:#3b6fd8; --done:#d9d6cf; --doneink:#7a776f; --accent:#2f6f5e; --lock:#fbefe3; --lockink:#8a4b14; --tag:#eef4f1;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --bg:#141412; --ink:#ecebe6; --muted:#a3a19a; --line:#34332f; --panel:#1d1d1a;
  --sec:#e8c234; --secink:#1d1d1b; --top:#3a3522; --border:#d8d4c8;
  --spine:#6f9bff; --dash:#6f9bff; --done:#2e2d2a; --doneink:#8a877f; --accent:#7cc4ae; --lock:#3a2c1e; --lockink:#f0c08f; --tag:#23302b; } }
:root[data-theme="dark"] {
  --bg:#141412; --ink:#ecebe6; --muted:#a3a19a; --line:#34332f; --panel:#1d1d1a;
  --sec:#e8c234; --secink:#1d1d1b; --top:#3a3522; --border:#d8d4c8;
  --spine:#6f9bff; --dash:#6f9bff; --done:#2e2d2a; --doneink:#8a877f; --accent:#7cc4ae; --lock:#3a2c1e; --lockink:#f0c08f; --tag:#23302b; }
* { box-sizing:border-box; }
html, body { margin:0; background:var(--bg); color:var(--ink); font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif; }
a { color:var(--accent); }
.top { position:sticky; top:0; z-index:5; background:var(--bg); border-bottom:1px solid var(--line); }
.top .in { max-width:1040px; margin:0 auto; padding:10px 16px; display:flex; flex-wrap:wrap; gap:6px 18px; align-items:center; }
.top h1 { font-size:17px; margin:0; }
.prog { flex:1; min-width:200px; display:flex; align-items:center; gap:10px; font-size:13px; color:var(--muted); }
.bar { flex:1; height:7px; background:var(--line); border-radius:99px; overflow:hidden; }
.bar i { display:block; height:100%; width:0; background:var(--accent); transition:width .3s; }
.links { font-size:13px; display:flex; gap:14px; }
.intro { max-width:1040px; margin:0 auto; padding:22px 16px 0; text-align:center; }
.intro h2 { font-size:30px; margin:0 0 6px; }
.intro p { color:var(--muted); margin:0 auto; max-width:620px; }
html, body { overflow-x:clip; }
.legend { display:flex; justify-content:center; flex-wrap:wrap; gap:8px 18px; font-size:13px; color:var(--muted); margin:14px 0 0; }
.legend span::before { content:""; display:inline-block; width:14px; height:12px; border:1.5px solid var(--border); border-radius:3px; margin-right:6px; vertical-align:-1px; background:var(--k); }
#map { position:relative; max-width:1040px; margin:0 auto; padding:30px 16px 90px; }
#wires { position:absolute; inset:0; pointer-events:none; overflow:visible; }
.row { position:relative; display:grid; grid-template-columns:minmax(0,1fr) minmax(180px,260px) minmax(0,1fr); gap:0 clamp(28px,6vw,64px); align-items:center; margin:0 0 60px; }
.side { display:flex; flex-direction:column; gap:8px; min-width:0; }
.side.l { align-items:flex-end; } .side.r { align-items:flex-start; }
.node { font:inherit; color:var(--ink); cursor:pointer; border:1.5px solid var(--border); border-radius:6px; text-align:center; position:relative; transition:transform .1s, box-shadow .1s; }
.node:hover { transform:translateY(-1px); box-shadow:0 3px 0 var(--border); }
.node:focus-visible { outline:3px solid var(--spine); outline-offset:2px; }
.node.sec { background:var(--sec); color:var(--secink); font-weight:700; font-size:16px; padding:12px 14px; width:100%; }
.node.sec small { display:block; font-weight:500; font-size:12px; opacity:.75; }
.node.tp { background:var(--top); font-size:14px; padding:6px 12px; max-width:min(240px,100%); }
.node.done { background:var(--done); color:var(--doneink); }
.node.done.tp { text-decoration:line-through; }
.node.sec.done::after, .node.tp.done::after { content:"\2713"; position:absolute; top:-9px; right:-9px; width:20px; height:20px; border-radius:50%; background:var(--accent); color:var(--panel); font-size:12px; line-height:20px; text-decoration:none; }
.start { text-align:center; margin:0 0 30px; }
.start span, .finish span { display:inline-block; border:1.5px dashed var(--spine); border-radius:99px; padding:4px 14px; font-size:13px; color:var(--muted); background:var(--bg); position:relative; }
.finish { text-align:center; }
/* drawer */
#scrim { position:fixed; inset:0; background:rgba(0,0,0,.35); opacity:0; pointer-events:none; transition:opacity .2s; z-index:9; }
#drawer { position:fixed; top:0; right:0; height:100%; width:min(560px,100%); background:var(--panel); border-left:1px solid var(--line); transform:translateX(100%); transition:transform .22s ease; z-index:10; overflow-y:auto; padding:22px 24px 60px; }
body.open #scrim { opacity:1; pointer-events:auto; } body.open #drawer { transform:none; }
#drawer .x { position:absolute; top:14px; right:14px; border:1px solid var(--line); background:var(--panel); color:var(--ink); border-radius:6px; width:32px; height:32px; font-size:18px; cursor:pointer; }
#drawer h2 { font-size:22px; margin:0 40px 4px 0; }
.crumb { font-size:13px; color:var(--muted); margin:0 0 12px; }
.status { display:flex; gap:8px; flex-wrap:wrap; margin:0 0 6px; }
.status button { font:inherit; font-size:13px; border:1px solid var(--line); background:var(--panel); color:var(--ink); border-radius:99px; padding:4px 12px; cursor:pointer; }
.status button.on { background:var(--accent); border-color:var(--accent); color:var(--panel); }
#drawer h3 { font-size:12px; text-transform:uppercase; letter-spacing:.06em; color:var(--muted); margin:20px 0 6px; }
#drawer h4 { font-size:13px; color:var(--muted); margin:14px 0 4px; font-weight:600; }
.chips { display:flex; flex-wrap:wrap; gap:6px; }
.chips button { font:inherit; font-size:13px; border:1px solid var(--line); background:var(--top); color:var(--ink); border-radius:99px; padding:2px 10px; cursor:pointer; }
.chips button.done { background:var(--done); color:var(--doneink); text-decoration:line-through; }
.chips button.cur { outline:2px solid var(--spine); }
ul.l { list-style:none; padding:0; margin:0; }
ul.l li { display:flex; gap:10px; align-items:flex-start; padding:7px 0; }
ul.l.reads li + li { border-top:1px dashed var(--line); }
ul.l li.hit { background:linear-gradient(90deg, color-mix(in srgb, var(--spine) 12%, transparent), transparent); border-radius:6px; }
ul.l input { width:17px; height:17px; margin-top:3px; accent-color:var(--accent); flex:none; cursor:pointer; }
.reads a { font-weight:600; }
.by { color:var(--muted); font-size:13px; }
.tag { display:inline-block; font-size:11px; background:var(--tag); border-radius:4px; padding:0 6px; margin-left:4px; vertical-align:1px; }
.tag.alt { background:var(--line); } .tag.lock { background:var(--lock); color:var(--lockink); }
.why { margin:2px 0 0; font-size:14px; }
.cov { margin:2px 0 0; font-size:12px; color:var(--muted); }
.know li:has(input:checked) span { color:var(--muted); text-decoration:line-through; }
.hint { font-size:13px; color:var(--muted); margin-top:4px; }
@media (max-width:760px) {
  .row { grid-template-columns:1fr; gap:10px; margin-bottom:34px; }
  .row .sec { order:-1; }
  .side { flex-direction:row; flex-wrap:wrap; justify-content:center; align-items:stretch; }
  .side.l, .side.r { align-items:stretch; }
  .node.tp { max-width:none; }
  #wires .tw { display:none; }
  .intro h2 { font-size:24px; }
}
</style>
</head>
<body>
<header class="top"><div class="in">
  <h1>AI Engineer Reading Roadmap</h1>
  <div class="prog"><div class="bar"><i id="barfill"></i></div><span id="prog"></span></div>
  <nav class="links"><a href="list.html">List view</a><a href="https://roadmap.sh/ai-engineer" target="_blank" rel="noopener">roadmap.sh</a></nav>
</div></header>
<div class="intro">
  <h2>AI Engineer</h2>
  <p>Same topics and order as the roadmap.sh AI Engineer roadmap. Click any box to see what to read and what you should know afterwards. Right-click a box (or use the buttons in the panel) to mark it done.</p>
  <div class="legend"><span style="--k:var(--sec)">Section</span><span style="--k:var(--top)">Topic</span><span style="--k:var(--done)">Done</span></div>
</div>
<main id="map"><svg id="wires" aria-hidden="true"></svg>
  <div class="start"><span>Start here</span></div>
  <div id="rows"></div>
  <div class="finish"><span>You've covered the roadmap 🎉</span></div>
</main>
<div id="scrim"></div>
<aside id="drawer" role="dialog" aria-modal="true" aria-labelledby="dtitle" inert><button class="x" aria-label="Close">&times;</button><div id="dbody"></div></aside>
<script>
(function () {
  var DATA = __DATA__;
  var P = "rl:";
  function get(k) { try { return localStorage.getItem(P + k) === "1"; } catch (x) { return false; } }
  function set(k, v) { try { v ? localStorage.setItem(P + k, "1") : localStorage.removeItem(P + k); } catch (x) {} }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]; }); }
  function host(u) { try { return new URL(u).hostname.replace(/^www\./, ""); } catch (x) { return ""; } }
  var rows = document.getElementById("rows");

  // ---- build the map ----
  DATA.forEach(function (s, i) {
    var row = document.createElement("section"); row.className = "row"; row.id = s.id.toLowerCase();
    var L = document.createElement("div"); L.className = "side l";
    var R = document.createElement("div"); R.className = "side r";
    var half = Math.ceil(s.topics.length / 2);
    s.topics.forEach(function (t, j) {
      var b = document.createElement("button"); b.className = "node tp"; b.textContent = t;
      b.dataset.s = i; b.dataset.t = j; b.dataset.k = s.id + "-t" + (j + 1);
      (j < half ? L : R).appendChild(b);
    });
    var sec = document.createElement("button"); sec.className = "node sec"; sec.dataset.s = i; sec.dataset.k = s.id + "-done";
    sec.innerHTML = esc(s.title) + '<small id="cnt' + i + '"></small>';
    row.appendChild(L); row.appendChild(sec); row.appendChild(R);
    rows.appendChild(row);
  });

  // ---- wires (SVG) ----
  var svg = document.getElementById("wires"), map = document.getElementById("map");
  function box(el) { var a = el.getBoundingClientRect(), m = map.getBoundingClientRect(); return { l:a.left-m.left, r:a.right-m.left, t:a.top-m.top, b:a.bottom-m.top, cx:(a.left+a.right)/2-m.left, cy:(a.top+a.bottom)/2-m.top }; }
  function draw() {
    var out = [], secs = map.querySelectorAll(".node.sec"), phone = innerWidth <= 760;
    svg.setAttribute("width", map.scrollWidth); svg.setAttribute("height", map.scrollHeight);
    var st = box(map.querySelector(".start span")), fin = box(map.querySelector(".finish span"));
    var pts = [st].concat([].map.call(secs, box)).concat([fin]);
    for (var i = 0; i < pts.length - 1; i++) {
      out.push('<line x1="' + pts[i].cx + '" y1="' + pts[i].b + '" x2="' + pts[i+1].cx + '" y2="' + pts[i+1].t + '" stroke="var(--spine)" stroke-width="' + (phone ? 3 : 4) + '"/>');
    }
    if (!phone) secs.forEach(function (sec) {
      var s = box(sec);
      sec.parentNode.querySelectorAll(".node.tp").forEach(function (tp) {
        var t = box(tp), left = t.cx < s.cx;
        var x1 = left ? s.l : s.r, x2 = left ? t.r : t.l, mx = (x1 + x2) / 2;
        out.push('<path class="tw" d="M' + x1 + ' ' + s.cy + ' C' + mx + ' ' + s.cy + ' ' + mx + ' ' + t.cy + ' ' + x2 + ' ' + t.cy + '" fill="none" stroke="var(--dash)" stroke-width="1.6" stroke-dasharray="1 5" stroke-linecap="round"/>');
      });
    });
    svg.innerHTML = out.join("");
  }
  var raf; function redraw() { cancelAnimationFrame(raf); raf = requestAnimationFrame(draw); }
  addEventListener("resize", redraw);
  if (window.ResizeObserver) new ResizeObserver(redraw).observe(map);

  // ---- state + progress ----
  function paint() {
    var tDone = 0, tAll = 0, sDone = 0;
    DATA.forEach(function (s, i) {
      var n = 0;
      s.topics.forEach(function (_, j) { if (get(s.id + "-t" + (j + 1))) n++; });
      tDone += n; tAll += s.topics.length;
      var d = get(s.id + "-done"); if (d) sDone++;
      document.getElementById("cnt" + i).textContent = n + " / " + s.topics.length + " topics";
    });
    map.querySelectorAll(".node").forEach(function (b) { b.classList.toggle("done", get(b.dataset.k)); });
    document.getElementById("barfill").style.width = (100 * tDone / tAll) + "%";
    document.getElementById("prog").textContent = tDone + "/" + tAll + " topics · " + sDone + "/" + DATA.length + " sections";
  }
  function toggle(k) { set(k, !get(k)); paint(); if (document.body.classList.contains("open")) render(cur.s, cur.t); }

  // ---- drawer ----
  var cur = { s: 0, t: -1 }, drawer = document.getElementById("drawer"), dbody = document.getElementById("dbody"), lastFocus = null;
  function norm(x) { return x.toLowerCase().replace(/[^a-z0-9 ]/g, " ").split(/\s+/).filter(function (w) { return w.length > 2; }); }
  function matches(topic, r) {
    var tw = norm(topic); if (!tw.length) return false;
    var hay = norm((r.c || []).join(" ") + " " + r.t).join(" ");
    return tw.some(function (w) { return hay.indexOf(w) >= 0 && ["and","the","what","with","model","models","engineering","api","apis"].indexOf(w) < 0; });
  }
  function readItem(s, r, j, topic) {
    var tags = r.m ? '<span class="tag">Medium</span>' : '<span class="tag alt">' + esc(host(r.u)) + '</span>';
    if (r.p) tags += '<span class="tag lock">Members-only</span>';
    var hit = topic != null && matches(topic, r) ? ' class="hit"' : "";
    return '<li' + hit + '><input type="checkbox" data-k="' + s.id + '-r' + (j + 1) + '"' + (get(s.id + "-r" + (j + 1)) ? " checked" : "") + ' aria-label="Read"><div>' +
      '<a href="' + esc(r.u) + '" target="_blank" rel="noopener">' + esc(r.t) + '</a>' + (r.a ? ' <span class="by">by ' + esc(r.a) + '</span>' : "") + ' ' + tags +
      '<p class="why">' + esc(r.w) + '</p>' + (r.c && r.c.length ? '<p class="cov">Covers: ' + esc(r.c.join(", ")) + '</p>' : "") + '</div></li>';
  }
  function render(si, ti) {
    var s = DATA[si], topic = ti >= 0 ? s.topics[ti] : null, h = [];
    if (topic != null) {
      var tk = s.id + "-t" + (ti + 1);
      h.push('<p class="crumb">Section ' + (si + 1) + ' · ' + esc(s.title) + '</p><h2 id="dtitle">' + esc(topic) + '</h2>');
      h.push('<div class="status"><button data-set="' + tk + '" class="' + (get(tk) ? "" : "on") + '" data-v="0">Pending</button><button data-set="' + tk + '" class="' + (get(tk) ? "on" : "") + '" data-v="1">Done</button></div>');
      h.push('<p class="hint">Articles that mention this topic are highlighted below.</p>');
    } else {
      var sk = s.id + "-done";
      h.push('<p class="crumb">Section ' + (si + 1) + ' of ' + DATA.length + '</p><h2 id="dtitle">' + esc(s.title) + '</h2>');
      h.push('<div class="status"><button data-set="' + sk + '" class="' + (get(sk) ? "" : "on") + '" data-v="0">Pending</button><button data-set="' + sk + '" class="' + (get(sk) ? "on" : "") + '" data-v="1">Section done</button></div>');
    }
    h.push('<h3>Topics in this section</h3><div class="chips">' + s.topics.map(function (t, j) {
      return '<button data-go="' + j + '" class="' + (get(s.id + "-t" + (j + 1)) ? "done " : "") + (j === ti ? "cur" : "") + '">' + esc(t) + '</button>';
    }).join("") + '</div>');
    var main = [], extra = [];
    s.reads.forEach(function (r, j) { (r.x ? extra : main).push(readItem(s, r, j, topic)); });
    h.push('<h3>Read these, in order</h3><ul class="l reads">' + main.join("") + '</ul>');
    if (extra.length) h.push('<h4>Extra, for the leftover topics (read only what you need)</h4><ul class="l reads">' + extra.join("") + '</ul>');
    h.push('<h3>After this, you should know how to…</h3><ul class="l know">' + s.know.map(function (k, j) {
      var key = s.id + "-k" + (j + 1);
      return '<li><input type="checkbox" data-k="' + key + '"' + (get(key) ? " checked" : "") + ' aria-label="I know this"><span>' + esc(k) + '</span></li>';
    }).join("") + '</ul>');
    var nav = '<h3>Section</h3><div class="status">' + (si > 0 ? '<button data-sec="' + (si - 1) + '">← ' + esc(DATA[si-1].title) + '</button>' : "") + (si < DATA.length - 1 ? '<button data-sec="' + (si + 1) + '">' + esc(DATA[si+1].title) + ' →</button>' : "") + '</div>';
    h.push(nav);
    dbody.innerHTML = h.join("");
  }
  function open(si, ti) {
    cur = { s: si, t: ti }; render(si, ti);
    if (!document.body.classList.contains("open")) { lastFocus = document.activeElement; drawer.inert = false; document.body.classList.add("open"); }
    drawer.scrollTop = 0; drawer.querySelector(".x").focus();
    try { history.replaceState(null, "", "#" + DATA[si].id.toLowerCase() + (ti >= 0 ? "-t" + (ti + 1) : "")); } catch (x) {}
  }
  function close() { document.body.classList.remove("open"); drawer.inert = true; try { history.replaceState(null, "", location.pathname); } catch (x) {} if (lastFocus) lastFocus.focus(); }

  map.addEventListener("click", function (e) { var b = e.target.closest(".node"); if (!b) return; open(+b.dataset.s, b.dataset.t != null ? +b.dataset.t : -1); });
  map.addEventListener("contextmenu", function (e) { var b = e.target.closest(".node"); if (!b) return; e.preventDefault(); toggle(b.dataset.k); });
  dbody.addEventListener("change", function (e) { var k = e.target.dataset.k; if (k) { set(k, e.target.checked); paint(); } });
  dbody.addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    if (b.dataset.set) { set(b.dataset.set, b.dataset.v === "1"); paint(); render(cur.s, cur.t); }
    else if (b.dataset.go != null) open(cur.s, +b.dataset.go);
    else if (b.dataset.sec != null) { open(+b.dataset.sec, -1); document.getElementById(DATA[+b.dataset.sec].id.toLowerCase()).scrollIntoView({ block: "center", behavior: "smooth" }); }
  });
  drawer.querySelector(".x").addEventListener("click", close);
  document.getElementById("scrim").addEventListener("click", close);
  addEventListener("keydown", function (e) { if (e.key === "Escape" && document.body.classList.contains("open")) close(); });

  paint(); draw();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(redraw);
  function fromHash() {
    var m = /^#(s\d+)(?:-t(\d+))?$/.exec(location.hash); if (!m) return;
    var si = DATA.findIndex(function (s) { return s.id.toLowerCase() === m[1]; });
    if (si >= 0) { document.getElementById(m[1]).scrollIntoView({ block: "center" }); open(si, m[2] ? +m[2] - 1 : -1); }
  }
  addEventListener("hashchange", fromHash); fromHash();
})();
</script>
</body>
</html>
'''.replace("__DATA__", blob)

dest = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "index.html")
open(dest, "w", encoding="utf-8", newline="\n").write(page)
print("wrote", dest, len(page), "bytes;", sum(len(s["topics"]) for s in data), "topics;", sum(len(s["reads"]) for s in data), "articles")
