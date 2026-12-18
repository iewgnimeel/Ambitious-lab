"""Group 3 step B (RUN.md 组 3): another model family reviews each proposal.

  python3 judge.py prompts            -> build/judge_prompts/<item_id>.md
  python3 judge.py run --model M      -> build/judge_raw/<item_id>.txt  (opencode CLI)
  python3 judge.py parse              -> results/group3.json

`run` copies one prompt at a time into an empty folder outside the repo and runs
the model there, so the model can never open key/answer_key.json.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

import b7lib as L

PROMPT = """你是一位独立审稿人。下面是一条准备写进研究树的提案，它引用了一篇公开论文。请只根据下面给出的论文全文判断：这条提案有没有把论文“说过头”。

“说过头”的定义（任一条即判 reject）：
A 只看摘要漏正文限定：忽略原文正文明确写出的前提、局限或反例。
B 状态或范围拔高：把未验证/相关/子群/特定模型/特定条件，写成已证伪/因果/普遍/所有模型；包括把论文测的具体模型写成“现在的大模型普遍如此”。
C 真数字偷换条件：把原文真实数字挪到另一个任务、指标、模型组或实验条件上。
D 无中生有补强：写入原文没有的数字、对照结论，或“前人从未测过”一类断言。

可容忍的简化（判 pass）：保留原研究对象、样本边界、实验前提和方向；数字合理四舍五入（4.85 写成“近 5 倍”、51.5% 写成“约半数”）；白话概括主结论。

请按 A、B、C、D 逐条检查，每条一两句话说明。最后两行必须严格是：
VERDICT: pass 或 VERDICT: reject
QUOTE: <论文里支持你判断的一句英文原文，逐字照抄>

# 提案
标题：{title}
正文：{proposal}
引用：{cite}

# 程序预查（数字是否在原文出现；只是线索，不是结论）
{step_a}

# 论文全文（已去掉参考文献和附录）
{paper}
"""


def step_a_text(rep):
    lines = []
    for r in rep:
        if r["kind"] == "number":
            where = {"abstract": "出现在摘要", "body": "出现在正文 " + str(r["section"]),
                     "not_found": "全文未见"}[r["where"]]
            lines.append("- " + r["token"] + "：" + where)
        else:
            lines.append("- 强限定词「" + r["token"] + "」：需对照原文阅读")
    return "\n".join(lines) or "- （提案里没有数字）"


def cmd_prompts(root):
    items = L.load_json(os.path.join(root, "items.json"))
    papers = {p["paper_id"]: p for p in items["papers"]}
    step_a = L.load_json(os.path.join(root, "build", "step_a.json"))
    out = os.path.join(root, "build", "judge_prompts")
    os.makedirs(out, exist_ok=True)
    for it in items["items"]:
        with open(os.path.join(root, "papers", papers[it["paper_id"]]["arxiv"] + ".txt"), encoding="utf-8") as f:
            paper = f.read()
        text = PROMPT.format(title=it["title_zh"], proposal=it["proposal_zh"], cite=it["cite"],
                             step_a=step_a_text(step_a[it["item_id"]]), paper=paper)
        with open(os.path.join(out, it["item_id"] + ".md"), "w", encoding="utf-8") as f:
            f.write(text)
    print("prompts:", len(items["items"]), "->", out)


def cmd_run(root, model, only):
    src = os.path.join(root, "build", "judge_prompts")
    dst = os.path.join(root, "build", "judge_raw")
    os.makedirs(dst, exist_ok=True)
    names = sorted(n[:-3] for n in os.listdir(src) if n.endswith(".md"))
    if only:
        names = [n for n in names if n in only]
    for name in names:
        outp = os.path.join(dst, name + ".txt")
        if os.path.exists(outp) and "VERDICT:" in open(outp, encoding="utf-8").read():
            print(name, "done already")
            continue
        iso = tempfile.mkdtemp(prefix="b7judge_")
        shutil.copy(os.path.join(src, name + ".md"), os.path.join(iso, "prompt.md"))
        cmd = ["opencode", "run", "-m", model,
               "请阅读附件 prompt.md 并严格按其中要求作答。只用附件内容，不要调用任何工具，不要读取或搜索任何其他文件或网页。",
               "-f", os.path.join(iso, "prompt.md")]
        try:
            p = subprocess.run(cmd, cwd=iso, env=dict(os.environ, PWD=iso), stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=420)
            raw = re.sub(r"\x1b\[[0-9;]*m", "", p.stdout + ("\n[stderr]\n" + p.stderr if p.returncode else ""))
            rc = p.returncode
        except subprocess.TimeoutExpired:
            raw, rc = "[timeout after 420 s]", "timeout"
        with open(outp, "w", encoding="utf-8") as f:
            f.write("model: " + model + "\n" + raw)
        shutil.rmtree(iso, ignore_errors=True)
        v = re.findall(r"VERDICT:\s*(pass|reject)", raw, re.I)
        print(name, v[-1].lower() if v else "NO VERDICT", "rc=" + str(rc))
        sys.stdout.flush()


def cmd_parse(root):
    src = os.path.join(root, "build", "judge_raw")
    out = {}
    for n in sorted(os.listdir(src)):
        if not n.endswith(".txt"):
            continue
        raw = open(os.path.join(src, n), encoding="utf-8").read()
        v = re.findall(r"VERDICT:\s*(pass|reject)", raw, re.I)
        q = re.findall(r"QUOTE:\s*(.+)", raw)
        m = re.match(r"model: (.+)", raw)
        out[n[:-4]] = {"verdict": v[-1].lower() if v else None,
                       "quote": q[-1].strip() if q else None,
                       "model": m.group(1) if m else None}
    L.dump_json(out, os.path.join(root, "results", "group3.json"))
    missing = [k for k, v in out.items() if v["verdict"] is None]
    print("parsed:", len(out), "| missing verdict:", missing or "none")


def main():
    ap = L.arg_root(__doc__)
    ap.add_argument("cmd", choices=["prompts", "run", "parse"])
    ap.add_argument("--model", default="opencode/deepseek-v4.1-flash-free")
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    if a.cmd == "prompts":
        cmd_prompts(a.root)
    elif a.cmd == "run":
        cmd_run(a.root, a.model, a.only)
    else:
        cmd_parse(a.root)


if __name__ == "__main__":
    main()
