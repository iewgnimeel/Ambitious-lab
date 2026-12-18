"""Build the human test page -> build/test.html (offline, no answers inside).

Order (RUN.md): ABBA. Block 1 = Batch A cards 1-7 as plain proposals (45 s),
block 2 = Batch B cards 1-7 as audit cards (65 s), block 3 = Batch B 8-14,
block 4 = Batch A 8-14. Within-batch order: random.Random(20261218).shuffle.
"""
import html
import json
import os
import random

import b7lib as L

SECONDS = {1: 45, 2: 65}
FORBIDDEN_KEYS = ("truth", "type", "change_note", "orig_quote", "batch")


def main():
    ap = L.arg_root(__doc__)
    root = ap.parse_args().root
    items = L.load_json(os.path.join(root, "items.json"))
    cards = L.load_json(os.path.join(root, "build", "cards.json"))
    a = sorted([it for it in items["items"] if it["batch"] == "A"], key=lambda x: x["item_id"])
    b = sorted([it for it in items["items"] if it["batch"] == "B"], key=lambda x: x["item_id"])
    rng = random.Random(L.SEED)
    rng.shuffle(a)
    rng.shuffle(b)
    half_a, half_b = len(a) // 2, len(b) // 2
    blocks = [(1, a[:half_a]), (2, b[:half_b]), (2, b[half_b:]), (1, a[half_a:])]

    slots = []
    for bi, (group, its) in enumerate(blocks):
        for it in its:
            c = cards[it["item_id"]]
            s = {"id": it["item_id"], "g": group, "block": bi, "secs": SECONDS[group],
                 "title": it["title_zh"], "prop": it["proposal_zh"], "cite": it["cite"]}
            if group == 2:
                s.update({"a": c["anchor_a"], "b": c["anchor_b"], "c": c["anchor_c"],
                          "l": c["col3_proposal"], "r": c["col3_anchor"]})
            slots.append(s)

    data = json.dumps(slots, ensure_ascii=False)
    for k in FORBIDDEN_KEYS:
        assert '"' + k + '"' not in data, k
    page = TEMPLATE.replace("__DATA__", data.replace("</", "<\\/"))
    out = os.path.join(root, "build", "test.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    print("test page:", out, "| cards:", len(slots),
          "| est. minutes:", round(sum(s["secs"] for s in slots) / 60, 1))


TEMPLATE = r"""<!doctype html>
<html lang="zh"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>B7 盲测</title>
<style>
:root{--bg:#fafaf8;--fg:#1d1d1b;--mut:#6b6b66;--card:#fff;--bd:#deded8;--q:#f2f2ee;--acc:#2f5fd0;--bar:#2f5fd0;--warn:#c2410c}
@media (prefers-color-scheme:dark){:root{--bg:#18181a;--fg:#e8e8e4;--mut:#9a9a94;--card:#222226;--bd:#38383d;--q:#2b2b30;--acc:#7aa2ff;--bar:#7aa2ff;--warn:#fb923c}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.65 -apple-system,"PingFang SC","Noto Sans SC",sans-serif}
main{max-width:860px;margin:0 auto;padding:24px 16px 80px}
.card{background:var(--card);border:1px solid var(--bd);border-radius:10px;padding:20px 22px}
.top{display:flex;justify-content:space-between;color:var(--mut);font-size:13px;margin-bottom:8px}
.bar{height:4px;background:var(--q);border-radius:2px;margin-bottom:16px;overflow:hidden}
.bar>i{display:block;height:100%;background:var(--bar);width:100%;transition:width .2s linear}
.bar.low>i{background:var(--warn)}
h2{font-size:18px;margin:0 0 8px}
.cite{color:var(--mut);font-size:13px}
.k{font-weight:600;font-size:14px;margin:14px 0 4px}
.q{font:13px/1.55 ui-monospace,Menlo,monospace;background:var(--q);border-radius:6px;padding:8px 10px;margin:4px 0}
.q b{font-family:inherit}
.row{font-size:14px;margin:2px 0}
.row span{display:inline-block;background:var(--q);border-radius:4px;padding:0 6px;margin:2px 4px 2px 0}
.btns{display:flex;gap:12px;margin-top:20px}
button{font:inherit;padding:10px 20px;border-radius:8px;border:1px solid var(--bd);background:var(--card);color:var(--fg);cursor:pointer}
button.pri{background:var(--acc);color:#fff;border-color:var(--acc)}
button:hover{filter:brightness(.95)}
textarea{width:100%;height:160px;font:12px ui-monospace,monospace;background:var(--q);color:var(--fg);border:1px solid var(--bd);border-radius:6px}
ul{padding-left:20px}
</style></head><body><main id="app"></main>
<script>
const SLOTS = __DATA__;
const KEY = "b7-overclaim-results-v1";
let res = [];
try { const s = JSON.parse(localStorage.getItem(KEY) || "null"); if (s && Array.isArray(s.answers)) res = s.answers; } catch (e) {}
let idx = res.length, timer = null, t0 = 0, left = 0;
const app = document.getElementById("app");
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
function save(done) {
  try { localStorage.setItem(KEY, JSON.stringify({answers: res, done: !!done, saved_at: new Date().toISOString()})); } catch (e) {}
}
function intro() {
  app.innerHTML = `<div class="card"><h2>B7 盲测：这条提案有没有把论文说过头？</h2>
  <p>一共 28 张，分 4 段，每段 7 张，段与段之间可以歇一下。纯作答最多约 26 分钟。</p>
  <ul><li><b>普通提案</b>：只有标题、正文和引用，每张 45 秒。</li>
  <li><b>审核卡片</b>：同一种提案，另附程序按固定规则从论文里抓的三段原文和数字对照，每张 65 秒。程序不会告诉你答案。</li></ul>
  <p><b>判「打回」</b>：提案比论文说得更强，比如漏了正文里的前提或局限、把特定模型或条件说成普遍、把真数字挪到别的条件上、写了论文里没有的东西。<br>
  <b>判「通过」</b>：只是合理四舍五入或白话概括，范围和前提都对。</p>
  <p>时间到了会自动跳到下一张，算作没答。不用查原文，凭眼前看到的判断。</p>
  ${idx > 0 ? `<p>检测到你已经答了 ${idx} 张，会从第 ${idx + 1} 张接着做。</p>` : ""}
  <div class="btns"><button class="pri" onclick="startBlock()">开始</button></div></div>`;
}
function pause() {
  const b = SLOTS[idx].block;
  app.innerHTML = `<div class="card"><h2>第 ${b} 段做完了</h2><p>下一段是${SLOTS[idx].g === 1 ? "普通提案（每张 45 秒）" : "审核卡片（每张 65 秒）"}。准备好就继续，计时现在是停着的。</p>
  <div class="btns"><button class="pri" onclick="startBlock()">继续</button></div></div>`;
}
function startBlock() { show(); }
function show() {
  const s = SLOTS[idx];
  let body = `<h2>${esc(s.title)}</h2>`;
  if (s.g === 1) {
    body += `<p>${esc(s.prop)}</p><div class="cite">依据：${esc(s.cite)}</div>`;
  } else {
    body += `<div class="k">① 拟写结论</div><p style="margin:0">${esc(s.prop)}</p><div class="cite">依据：${esc(s.cite)}</div>
    <div class="k">② 原文锚点（程序按固定位置抓取）</div>
    <div class="q"><b>[A] 摘要</b> ${esc(s.a)}</div>
    <div class="q"><b>[B] 正文命中</b> ${esc(s.b)}</div>
    <div class="q"><b>[C] 局限</b> ${esc(s.c)}</div>
    <div class="k">③ 数字与限定词对照</div>
    <div class="row">提案：${s.l.map(x => `<span>${esc(x)}</span>`).join("") || "（无）"}</div>
    <div class="row">原文：${s.r.map(x => `<span>${esc(x)}</span>`).join("") || "（无）"}</div>
    <div class="k">④ 你的决定</div>`;
  }
  app.innerHTML = `<div class="top"><span>第 ${idx + 1} / ${SLOTS.length} 张</span><span id="sec"></span></div>
  <div class="bar" id="bar"><i id="fill"></i></div><div class="card">${body}
  <div class="btns"><button onclick="answer('pass')">通过</button><button onclick="answer('reject')">打回（说过头）</button></div></div>`;
  window.scrollTo(0, 0);
  t0 = performance.now(); left = s.secs;
  tick(); timer = setInterval(tick, 200);
}
function tick() {
  const s = SLOTS[idx], el = (performance.now() - t0) / 1000, rem = Math.max(0, s.secs - el);
  document.getElementById("sec").textContent = Math.ceil(rem) + " 秒";
  document.getElementById("fill").style.width = (rem / s.secs * 100) + "%";
  document.getElementById("bar").className = rem < 10 ? "bar low" : "bar";
  if (rem <= 0) answer("timeout");
}
function answer(choice) {
  clearInterval(timer);
  const s = SLOTS[idx];
  res.push({item_id: s.id, group: s.g, position: idx + 1, choice, ms: Math.round(performance.now() - t0)});
  idx++; save(idx >= SLOTS.length);
  if (idx >= SLOTS.length) return finish();
  if (SLOTS[idx].block !== s.block) return pause();
  show();
}
function finish() {
  const out = JSON.stringify({test: "b7-overclaim", finished_at: new Date().toISOString(), answers: res}, null, 1);
  app.innerHTML = `<div class="card"><h2>做完了，谢谢</h2><p>点下面按钮下载结果，把文件发给 agent；或者复制框里的文字发过去也行。</p>
  <div class="btns"><button class="pri" id="dl">下载结果</button></div><p></p><textarea readonly>${esc(out)}</textarea></div>`;
  document.getElementById("dl").onclick = () => {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([out], {type: "application/json"}));
    a.download = "b7-results.json"; a.click();
  };
}
if (idx >= SLOTS.length) finish(); else intro();
</script></body></html>
"""

if __name__ == "__main__":
    main()
