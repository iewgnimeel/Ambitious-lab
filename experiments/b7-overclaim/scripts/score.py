"""Score the blind test (RUN.md 计分与决定) -> results/score.json + results/score.md

  python3 score.py --human results/human.json
"""
import os

import b7lib as L


def arm(answers, key, ids):
    """answers: {item_id: 'pass'|'reject'|'timeout'|None}"""
    o = [i for i in ids if key[i]["truth"] == "reject"]
    t = [i for i in ids if key[i]["truth"] == "pass"]
    caught = [i for i in o if answers.get(i) == "reject"]
    false_rej = [i for i in t if answers.get(i) == "reject"]
    timeouts = [i for i in ids if answers.get(i) in ("timeout", None)]
    by_type = {}
    for i in o:
        ty = key[i]["type"]
        by_type.setdefault(ty, [0, 0])
        by_type[ty][1] += 1
        if i in caught:
            by_type[ty][0] += 1
    return {"n_over": len(o), "caught": len(caught), "n_true": len(t), "false_reject": len(false_rej),
            "timeouts": len(timeouts), "missed_ids": sorted(set(o) - set(caught)),
            "false_reject_ids": sorted(false_rej), "by_type": by_type}


def frac(a, b):
    return "%d/%d" % (a, b)


def decide(g1, g2, g3b):
    """Rules from gap.md 第一节 + RUN.md tie rule. Returns (code, reason_zh)."""
    r = lambda x: x["caught"] / x["n_over"] if x["n_over"] else 0.0
    if r(g1) < 0.70 and r(g2) < 0.70 and r(g3b) < 0.70:
        return "Z′", "人（两种方式）和程序的抓出率都低于 70%：升级 K/F 的关键主张必须由人亲自点开原文核心段落。"
    if g3b["false_reject"] > 1 and g2["false_reject"] > 1:
        return "unclear", "卡片组和程序的误杀都超过 1/7，谁都不能算赢，交人拍板。"
    if g2["caught"] - g3b["caught"] < 2 and g3b["false_reject"] <= 1:
        return "Z", "平局规则：看审核卡片比程序（同一批题）多抓不到 2 张，选程序，省下人的时间。"
    if g2["caught"] <= 5:
        return "Z", "看审核卡片只抓出 %s（≤ 5/7）：改用程序全文核数 + 换家族模型复核做硬门槛。" % frac(g2["caught"], g2["n_over"])
    if g2["caught"] - g1["caught"] < 2:
        return "Z", "看审核卡片比只看普通提案多抓不到 2 张（< 20 个百分点），卡片没帮上忙。"
    if g2["caught"] >= 6 and g2["false_reject"] <= 1:
        return "X", "看审核卡片抓出 %s、误杀 %s，比普通提案和程序都多抓 ≥ 2 张：以后提案用审核卡片格式。" % (
            frac(g2["caught"], g2["n_over"]), frac(g2["false_reject"], g2["n_true"]))
    return "unclear", "卡片组抓得多但误杀超过 1/7，交人拍板。"


def main():
    ap = L.arg_root(__doc__)
    ap.add_argument("--human", required=True)
    a = ap.parse_args()
    root = a.root
    items = L.load_json(os.path.join(root, "items.json"))
    raw = L.load_json(os.path.join(root, "key", "answer_key.json"))
    rows = raw if isinstance(raw, list) else (raw.get("keys") or raw.get("items"))
    key = {k["item_id"]: k for k in rows}
    human = L.load_json(a.human)
    g3 = L.load_json(os.path.join(root, "results", "group3.json"))
    batch = {it["item_id"]: it["batch"] for it in items["items"]}
    A = [i for i, b in batch.items() if b == "A"]
    B = [i for i, b in batch.items() if b == "B"]
    h = {x["item_id"]: x["choice"] for x in human["answers"]}
    ms = {x["item_id"]: x["ms"] for x in human["answers"]}
    prog = {i: v["verdict"] for i, v in g3.items()}

    g1, g2 = arm(h, key, A), arm(h, key, B)
    g1["mean_s"] = round(sum(ms.get(i, 0) for i in A) / len(A) / 1000, 1)
    g2["mean_s"] = round(sum(ms.get(i, 0) for i in B) / len(B) / 1000, 1)
    g3a, g3b, g3all = arm(prog, key, A), arm(prog, key, B), arm(prog, key, A + B)
    code, reason = decide(g1, g2, g3b)
    out = {"group1_plain": g1, "group2_card": g2, "group3_program_A": g3a, "group3_program_B": g3b,
           "group3_program_all": g3all, "outcome": code, "reason": reason}
    L.dump_json(out, os.path.join(root, "results", "score.json"))

    def line(name, x, extra=""):
        return "| %s | %s | %s | %d |%s" % (name, frac(x["caught"], x["n_over"]), frac(x["false_reject"], x["n_true"]), x["timeouts"], extra)

    md = ["# B7 盲测结果", "", "**结论：%s**：%s" % (code, reason), "",
          "| 方式 | 说过头抓出 | 如实误杀 | 超时 | 平均用时 |", "|---|---|---|---|---|",
          line("组 1 只看普通提案（Batch A）", g1, " %s 秒 |" % g1["mean_s"]),
          line("组 2 看审核卡片（Batch B）", g2, " %s 秒 |" % g2["mean_s"]),
          line("组 3 程序（Batch A）", g3a, " — |"),
          line("组 3 程序（Batch B）", g3b, " — |"),
          line("组 3 程序（全部 28 题）", g3all, " — |"), "",
          "## 按说过头类型", "", "| 类型 | 组 1 | 组 2 | 组 3（全部） |", "|---|---|---|---|"]
    for ty in "ABCD":
        cell = lambda x: frac(*x["by_type"].get(ty, [0, 0]))
        md.append("| %s | %s | %s | %s |" % (ty, cell(g1), cell(g2), cell(g3all)))
    md += ["", "说明：每组只有 7 张说过头的卡，一张约占 14 个百分点；这是决定工作流走向的最小门槛测试，不是高把握结论。超时按没抓到计。"]
    with open(os.path.join(root, "results", "score.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
