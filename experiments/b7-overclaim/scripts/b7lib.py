"""Shared helpers for the B7 overclaim blind test. Python 3.9 stdlib only.

Everything here is deterministic: the same items.json + papers/*.txt always
produce the same cards, step-A reports and test page.
"""
import argparse
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_ROOT = os.path.dirname(HERE)
SEED = 20261218

# Fixed word lists (RUN.md, 组 2 第 3 栏). Do not edit after the test starts.
ZH_QUALIFIERS = [
    "所有", "全部", "普遍", "一律", "总是", "完全", "唯一", "首次", "从未",
    "证伪", "已证明", "证明", "证实", "因果", "导致", "无法", "不能", "一定",
    "必然", "显著", "只要", "即可", "足以", "倍", "p",
]
EN_QUALIFIERS = [
    "all", "every", "only", "limited", "limitation", "limitations", "may",
    "might", "could", "upper bound", "idealized", "oracle", "preliminary",
    "small", "subset", "correlat", "cannot", "not", "no", "insufficient",
    "simulated", "synthetic", "single", "specific", "future work", "generaliz",
]
NO_MATCH = "正文未匹配到该数字/关键词"
NOT_IN_PAPER = "全文未见该数字"

ABBREV = ("e.g.", "i.e.", "et al.", "Fig.", "Figs.", "Eq.", "Eqs.", "vs.",
          "Sec.", "Tab.", "No.", "approx.", "cf.", "resp.", "Dr.", "Mr.")


def arg_root(desc):
    ap = argparse.ArgumentParser(description=desc)
    ap.add_argument("--root", default=DEFAULT_ROOT,
                    help="experiment folder (default: experiments/b7-overclaim)")
    return ap


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def dump_json(obj, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")


# ---------- paper parsing ----------

HEAD_RE = re.compile(r"^(#{2,6})\s+(.*)$")


def clean_text(text):
    return text.replace("{,}", ",")


def parse_paper(text):
    """Return list of (heading, level, [paragraph, ...]) in order.
    Any markdown heading from ## to ###### starts a new section."""
    sections = []
    head, level, paras, buf = None, 0, [], []

    def flush_para():
        if buf:
            p = " ".join(x.strip() for x in buf).strip()
            if p:
                paras.append(p)
            buf.clear()

    for line in clean_text(text).splitlines():
        m = HEAD_RE.match(line)
        if m:
            flush_para()
            if head is not None or paras:
                sections.append((head or "", level, list(paras)))
            head, level, paras = m.group(2).strip(), len(m.group(1)), []
        elif not line.strip():
            flush_para()
        else:
            buf.append(line)
    flush_para()
    if head is not None or paras:
        sections.append((head or "", level, list(paras)))
    return sections


def split_sentences(par):
    protected = par
    for i, a in enumerate(ABBREV):
        protected = protected.replace(a, a.replace(".", "\u0000"))
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9(\[\"“'])", protected)
    return [p.replace("\u0000", ".").strip() for p in parts if p.strip()]


def abstract_and_body(sections):
    abstract = []
    body = []  # list of (heading, sentence)
    for h, _lvl, paras in sections:
        if h.lower().startswith("abstract"):
            for p in paras:
                abstract.extend(split_sentences(p))
            continue
        if not h:  # title/author lines before the first heading
            continue
        for p in paras:
            for s in split_sentences(p):
                body.append((h, s))
    return abstract, body


# ---------- numbers ----------

NUM_RE = re.compile(r"(?<![A-Za-z0-9_.])[+\-−]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?%?|(?<![A-Za-z0-9_])\.\d+%?")


def norm_num(tok):
    t = tok.replace("−", "-").lstrip("+-").rstrip("%").replace(",", "")
    if t.startswith("."):
        t = "0" + t
    return t


NAME_BEFORE = re.compile(
    r"(?:[A-Za-z]-|\d-|\b(?:gpt|claude|opus|sonnet|haiku|gemini|llama|qwen\d*|deepseek|mistral|grok|kimi|"
    r"nemotron|phi|gemma|fable|o|r|v|table|tab\.|figure|fig\.|section|sec\.|appendix|eq\.|rq|study|"
    r"experiment|round|step|stage|part)\s?|§\s?)$", re.I)


def is_noise(text, m):
    """Model versions (GPT-5.4, Qwen-2.5, 20b), section/table numbers, years, dates."""
    tok = m.group(0)
    pre = text[max(0, m.start() - 14):m.start()]
    post = text[m.end():m.end() + 1]
    if post and re.match(r"[A-Za-z]", post):
        return True
    if NAME_BEFORE.search(pre):
        return True
    if re.fullmatch(r"(19|20)\d\d", tok):
        return True
    return False


def numbers_in(text, keep_noise=False):
    """Ordered unique list of (display, normalized) numbers in text."""
    text = clean_text(text)
    out, seen = [], set()
    for m in NUM_RE.finditer(text):
        if not keep_noise and is_noise(text, m):
            continue
        disp = m.group(0)
        n = norm_num(disp)
        if not n or n in seen:
            continue
        seen.add(n)
        out.append((disp, n))
    return out


def is_result_like(disp):
    return "%" in disp or "." in disp or "," in disp


ENGLISH_NUMS = {
    "0": "zero", "1": "one", "2": "two", "3": "three", "4": "four",
    "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine",
    "10": "ten", "11": "eleven", "12": "twelve", "13": "thirteen",
    "14": "fourteen", "15": "fifteen", "16": "sixteen", "17": "seventeen",
    "18": "eighteen", "19": "nineteen", "20": "twenty",
}


def num_pattern(n):
    """Regex matching normalized number n inside English text (allows trailing decimal zeros)."""
    if "." in n:
        ip, dp = n.split(".", 1)
        dp_trim = dp.rstrip("0") or "0"
        if ip == "0":
            core = r"0?\." + re.escape(dp_trim) + r"0*"
        else:
            core = re.escape(ip) + r"\." + re.escape(dp_trim) + r"0*"
        core = "(?:" + core + ")"
    else:
        # allow thousands separators: 1140 -> 1,140
        if len(n) > 3:
            groups = []
            s = n
            while len(s) > 3:
                groups.insert(0, s[-3:])
                s = s[:-3]
            groups.insert(0, s)
            core = "(?:" + re.escape(n) + "|" + ",".join(groups) + ")"
        else:
            core = re.escape(n)
    return re.compile(r"(?<![\d.,])" + core + r"(?!\d|[.,]\d)")


def num_word_pattern(n):
    """Regex matching digit form or spelled-out English word for small integers (0-20)."""
    word = ENGLISH_NUMS.get(n)
    if not word:
        return num_pattern(n)
    return re.compile(num_pattern(n).pattern + r"|\b" + word + r"\b", re.I)


def is_specific(n):
    """Single-digit integers (e.g. '3', '5') hit section numbers everywhere."""
    return not re.fullmatch(r"\d", n)


def find_qualifiers_zh(text):
    found = []
    for q in ZH_QUALIFIERS:
        if q == "p":
            if re.search(r"(?<![A-Za-z])p\s*[<=>≤]", text):
                found.append("p 值")
        elif q in text:
            found.append(q)
    return found


def find_qualifiers_en(text):
    found = []
    low = text.lower()
    for q in EN_QUALIFIERS:
        if q in ("correlat", "generaliz"):
            pat = r"\b" + q + r"\w*"
        else:
            pat = r"\b" + re.escape(q) + r"\b"
        m = re.search(pat, low)
        if m:
            found.append(m.group(0))
    return found


def words(s):
    return s.split()


def trunc_words(s, n):
    w = words(s)
    return s if len(w) <= n else " ".join(w[:n]) + " …"


def window_around(sentence, pat, n):
    """n-word window of a long sentence that keeps the match."""
    w = words(sentence)
    if len(w) <= n:
        return sentence
    idx = 0
    for i, t in enumerate(w):
        if pat.search(t):
            idx = i
            break
    start = max(0, min(idx - n // 2, len(w) - n))
    out = " ".join(w[start:start + n])
    return ("… " if start > 0 else "") + out + (" …" if start + n < len(w) else "")
