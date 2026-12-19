#!/usr/bin/env python3
"""Build one-page views of the research tree from the markdown files.

  python3 scripts/build_site.py            # public page  -> docs/index.html (for GitHub Pages)
  python3 scripts/build_site.py --private  # private page -> board.html in the git-ignored local folder (adds who is working on what)

The public page reads only tree/*.md. The private page also reads claims.md from the git-ignored local folder,
an append-only table where each chat writes one line when it starts and one when it stops.
Standard library only.
"""
import argparse
import datetime as dt
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TREE = ROOT / "tree"
REPO_URL = "https://github.com/iewgnimeel/Ambitious-lab/blob/main/"

STATUS = {
    "K": ("已知", "k"), "H": ("假设", "h"), "U": ("未知", "u"),
    "C": ("有争议", "c"), "F": ("证伪", "f"),
}
# E-branch keeps the old tree's own words; "有支持" is a supported hypothesis, not known.
E_STATUS = {"有支持": "h", "测试中": "h", "开放": "u"}
BRANCH_RE = re.compile(r"^## ([A-E]) · (.+)$")
NODE_RE = re.compile(r"^- \*\*([A-E]\d+) · (.+?)\*\*(.*)$")
EH_RE = re.compile(r"^  - (E-H\d+) (.+?) · (\S+)")


def inline(text, link_base=""):
    """Tiny markdown-inline renderer: escape, then bold/code/strike/links."""
    t = html.escape(text, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"~~(.+?)~~", r"<s>\1</s>", t)

    def link(m):
        label, url = m.group(1), m.group(2)
        if not re.match(r"^(https?:|t3-thread:|#)", url):
            url = link_base + url
        return f'<a href="{html.escape(url)}">{label}</a>'

    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)


def first_status(s):
    m = re.search(r"\b([KHUCF])\b", s)
    return m.group(1) if m else "U"


def parse_research():
    branches, cur, node = [], None, None
    for line in (TREE / "RESEARCH.md").read_text().splitlines():
        if line.startswith("## "):
            m = BRANCH_RE.match(line)
            cur = {"id": m.group(1), "title": m.group(2), "nodes": []} if m else None
            if cur:
                branches.append(cur)
            node = None
            continue
        if not cur:
            continue
        m = NODE_RE.match(line)
        if m:
            rest = m.group(3)
            sm = re.search(r"状态\s*([KHUCF](?:\s*/\s*[KHUCF])?)", rest)
            node = {"id": m.group(1), "title": m.group(2), "status": sm.group(1) if sm else "",
                    "next": "", "known": ""}
            cur["nodes"].append(node)
            continue
        m = EH_RE.match(line)
        if m and cur["id"] == "E":
            word = next((w for w in E_STATUS if m.group(3).startswith(w)), m.group(3))
            cur["nodes"].append({"id": m.group(1), "title": m.group(2), "status": "",
                                 "eword": word, "next": "", "known": ""})
            node = None
            continue
        if node and line.startswith("  - 状态："):
            node["status"] = line.split("：", 1)[1].strip()
        elif node and line.startswith("  - 下一步："):
            node["next"] = line.split("：", 1)[1].strip()
        elif node and line.startswith("  - 现在知道的："):
            node["known"] = line.split("：", 1)[1].strip()
    return branches


def parse_state():
    text = (TREE / "STATE.md").read_text()
    upd = re.search(r"\*\*更新于 (.+?)\*\*", text)
    sections, name = {}, None
    for line in text.splitlines():
        if line.startswith("## "):
            name = line[3:].strip()
            sections[name] = []
        elif name:
            sections[name].append(line)
    decided = [l[2:] for l in sections.get("已定", []) if l.startswith("- ")]
    nxt = " ".join(l for l in sections.get("下一步", []) if l.strip())
    return {"updated": upd.group(1) if upd else "", "decided": decided, "next": nxt}


def parse_proposals():
    out, section = [], None
    for line in (TREE / "PROPOSALS.md").read_text().splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
        elif section == "待看" and line.startswith("### P-"):
            pid, _, title = line[4:].partition(" · ")
            out.append({"id": pid.strip(), "title": title.strip()})
    return out


def parse_claims(path):
    """Rows: | 日期 | 开工/收工 | 节点(逗号分隔) | 在做什么 | 对话 |"""
    rows = []
    if not path.exists():
        return rows
    for line in path.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5 or not re.match(r"\d{4}-\d{2}-\d{2}", cells[0]):
            continue
        rows.append({"date": cells[0], "kind": cells[1], "nodes": re.split(r"[,，\s]+", cells[2]),
                     "what": cells[3], "who": cells[4]})
    active = {}
    for r in rows:  # file order = time order; a 收工 row closes the matching 开工
        for n in r["nodes"]:
            key = (n, r["who"])
            if r["kind"].startswith("开工"):
                active[key] = r
            elif r["kind"].startswith("收工"):
                active.pop(key, None)
    by_node = {}
    for (n, _), r in active.items():
        by_node.setdefault(n, []).append(r)
    return rows, by_node


CSS = """
:root{--bg:#f6f5f1;--card:#fff;--fg:#1d1f22;--muted:#6b6f76;--line:#e2e0da;
--k:#2f7d4f;--h:#2d5fa8;--u:#7a7f87;--c:#b0711b;--f:#b23a3a;--work:#7a3fb0}
@media (prefers-color-scheme:dark){:root{--bg:#16171a;--card:#1f2125;--fg:#e8e6e1;--muted:#9a9ea6;--line:#33353a;
--k:#5cb87f;--h:#6d9be0;--u:#9aa0a8;--c:#e0a04a;--f:#e06a6a;--work:#b98ae6}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);
font:15px/1.6 -apple-system,"PingFang SC","Helvetica Neue",sans-serif}
main{max-width:1100px;margin:0 auto;padding:24px 18px 60px}
h1{font-size:24px;margin:0 0 4px}h2{font-size:18px;margin:28px 0 10px}
.sub{color:var(--muted);font-size:13px}
a{color:var(--h)}code{font-size:.9em;background:var(--line);padding:0 4px;border-radius:4px}
.box{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:10px 0}
.legend span{margin-right:12px;font-size:13px;white-space:nowrap}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:12px}
.node{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--u);
border-radius:8px;padding:10px 12px}
.node.k{border-left-color:var(--k)}.node.h{border-left-color:var(--h)}.node.c{border-left-color:var(--c)}
.node.f{border-left-color:var(--f)}.node.working{box-shadow:0 0 0 2px var(--work)}
.nid{font-weight:700;margin-right:6px}.pill{font-size:12px;padding:1px 7px;border-radius:9px;
color:#fff;background:var(--u);margin-left:6px;white-space:nowrap}
.pill.k{background:var(--k)}.pill.h{background:var(--h)}.pill.c{background:var(--c)}.pill.f{background:var(--f)}
.pill.w{background:var(--work)}
.next{color:var(--muted);font-size:13px;margin-top:4px}
.work{font-size:13px;margin-top:6px;color:var(--work)}
details summary{cursor:pointer;color:var(--muted);font-size:13px}
ul{padding-left:20px;margin:6px 0}li{margin:3px 0}
table{border-collapse:collapse;width:100%;font-size:13px}td,th{border-bottom:1px solid var(--line);
padding:5px 6px;text-align:left;vertical-align:top}
"""


def pill(status, eword=None):
    if eword:
        cls = E_STATUS.get(eword, "u")
        return f'<span class="pill {cls}">原树：{html.escape(eword)}</span>', cls
    s = first_status(status) if status else "U"
    label, cls = STATUS[s]
    return f'<span class="pill {cls}">{html.escape(status or s)} {label}</span>', cls


def render(private):
    branches, state, props = parse_research(), parse_state(), parse_proposals()
    link_base = "../tree/" if private else REPO_URL + "tree/"
    claims_rows, working = parse_claims(ROOT / "private" / "claims.md") if private else ([], {})
    now = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    p = []
    title = "研究树 · 私有总览" if private else "研究树：信息差 × agent × 人"
    p.append(f"<!DOCTYPE html><html lang='zh'><head><meta charset='utf-8'>"
             f"<meta name='viewport' content='width=device-width,initial-scale=1'>"
             f"<title>{title}</title><style>{CSS}</style></head><body><main>")
    p.append(f"<h1>{title}</h1><div class='sub'>树更新于 {html.escape(state['updated'])} · 页面生成于 {now}"
             f" · 源文件：<a href='{link_base}STATE.md'>STATE</a> · <a href='{link_base}RESEARCH.md'>RESEARCH</a>"
             f" · <a href='{link_base}PROPOSALS.md'>PROPOSALS</a></div>")

    if private:
        active = sorted({(r["who"], r["what"], r["date"], ",".join(n for n, rs in working.items() if r in rs))
                         for rs in working.values() for r in rs}, key=lambda x: x[2], reverse=True)
        p.append("<h2>正在做（各对话自己登记）</h2><div class='box'>")
        if active:
            p.append("<table><tr><th>对话</th><th>节点</th><th>在做什么</th><th>开工</th></tr>")
            for who, what, date, nodes in active:
                p.append(f"<tr><td>{inline(who, link_base)}</td><td>{html.escape(nodes)}</td>"
                         f"<td>{inline(what, link_base)}</td><td>{date}</td></tr>")
            p.append("</table>")
        else:
            p.append("<div class='sub'>现在没有对话登记在做。</div>")
        p.append("</div>")

    p.append(f"<h2>下一步</h2><div class='box'>{inline(state['next'], link_base)}</div>")
    if props:
        p.append(f"<h2>等你看的提案（{len(props)}）</h2><div class='box'><ul>")
        for pr in props:
            p.append(f"<li><b>{html.escape(pr['id'])}</b> {inline(pr['title'], link_base)}</li>")
        p.append("</ul></div>")

    p.append("<h2>节点</h2><div class='legend'>" + "".join(
        f"<span><span class='pill {c}'>{k}</span> {l}</span>" for k, (l, c) in STATUS.items())
        + ("<span><span class='pill w'>●</span> 有对话正在做</span>" if private else "") + "</div>")
    for b in branches:
        p.append(f"<h2>{b['id']} · {inline(b['title'], link_base)}</h2>")
        for r in working.get(b["id"], []):
            p.append(f"<div class='work'>● 整枝：{inline(r['who'], link_base)}：{inline(r['what'], link_base)}"
                     f"（{r['date']} 起）</div>")
        p.append("<div class='grid'>")
        for n in b["nodes"]:
            pl, cls = pill(n["status"], n.get("eword"))
            w = working.get(n["id"], [])
            p.append(f"<div class='node {cls}{' working' if w else ''}'>"
                     f"<span class='nid'>{n['id']}</span>{inline(n['title'], link_base)}{pl}")
            if n["next"]:
                p.append(f"<div class='next'>下一步：{inline(n['next'], link_base)}</div>")
            if n["known"]:
                p.append(f"<details><summary>现在知道的</summary>{inline(n['known'], link_base)}</details>")
            for r in w:
                p.append(f"<div class='work'>● {inline(r['who'], link_base)}：{inline(r['what'], link_base)}"
                         f"（{r['date']} 起）</div>")
            p.append("</div>")
        p.append("</div>")

    p.append("<h2>已定</h2><div class='box'><details><summary>展开全部 "
             f"{len(state['decided'])} 条</summary><ul>")
    for d in state["decided"]:
        p.append(f"<li>{inline(d, link_base)}</li>")
    p.append("</ul></details></div>")

    if private and claims_rows:
        p.append("<h2>登记记录（最近 30 条）</h2><div class='box'><table>"
                 "<tr><th>日期</th><th></th><th>节点</th><th>在做什么</th><th>对话</th></tr>")
        for r in claims_rows[-30:][::-1]:
            p.append(f"<tr><td>{r['date']}</td><td>{html.escape(r['kind'])}</td><td>{html.escape(','.join(r['nodes']))}</td>"
                     f"<td>{inline(r['what'], link_base)}</td><td>{inline(r['who'], link_base)}</td></tr>")
        p.append("</table></div>")
    p.append("</main></body></html>")
    return "\n".join(p)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--private", action="store_true", help="build the local board with chat claims")
    a = ap.parse_args()
    out = (ROOT / "private" / "board.html") if a.private else (ROOT / "docs" / "index.html")
    out.parent.mkdir(exist_ok=True)
    out.write_text(render(a.private))
    print(out.relative_to(ROOT))


if __name__ == "__main__":
    sys.exit(main())
