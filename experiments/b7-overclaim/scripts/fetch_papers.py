#!/usr/bin/env python3
"""Fetch arXiv HTML full texts and convert them to plain text (stdlib only).

Usage:
  python3 scripts/fetch_papers.py                 # every paper in items.json
  python3 scripts/fetch_papers.py --ids 2601.01234 2602.04321
  python3 scripts/fetch_papers.py --from-cache    # re-convert saved HTML only

Output: papers/<arxiv_id>.txt
  - starts with "## Abstract", then the abstract
  - every section / subsection heading on its own line ("## 5 Limitations",
    "### 4.2 Results", "#### Paragraph title")
  - References (ltx_bibliography), Appendix (ltx_appendix) and anything after
    a References / Supplementary / Appendix heading are dropped
  - inline math is replaced by its LaTeX alttext; tables become " | " rows
Raw HTML is cached in papers/html/<arxiv_id>.html and the resolved URL plus
sha256 of the text are written to papers/MANIFEST.tsv, so the conversion can
be re-run deterministically.
"""
import argparse
import hashlib
import html
import json
import re
import sys
import time
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (research-fetch; stdlib urllib)"

SKIP_CLASSES = {
    "ltx_bibliography", "ltx_appendix", "ltx_page_footer", "ltx_page_header",
    "ltx_authors", "ltx_dates", "ltx_note_mark", "ltx_tag_note",
    "ltx_TOC", "ltx_role_affiliation", "ltx_keywords", "ltx_acknowledgements",
    "ltx_classification",
}
SKIP_TAGS = {"script", "style", "nav", "header", "footer", "button", "annotation",
             "annotation-xml", "svg", "noscript"}
BLOCK_TAGS = {"p", "div", "li", "figcaption", "tr", "table", "section", "article",
              "ul", "ol", "blockquote", "figure", "dd", "dt", "br"}
HEADING_LEVEL = {"h1": "#", "h2": "##", "h3": "###", "h4": "####", "h5": "####",
                 "h6": "####"}
VOID = {"br", "img", "hr", "meta", "link", "input", "col", "area", "base",
        "embed", "source", "track", "wbr"}


class Converter(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []          # list of lines/blocks
        self.buf = []          # current inline buffer
        self.stack = []        # (tag, skip, is_heading, extra)
        self.skip_depth = 0
        self.in_abstract = False
        self.abstract_done = False
        self.heading = None    # (prefix, parts)
        self.cell_sep_pending = False

    # ---- helpers -------------------------------------------------------
    def flush(self):
        text = " ".join("".join(self.buf).split())
        self.buf = []
        if text:
            self.out.append(text)

    def emit_line(self, line):
        self.flush()
        self.out.append(line)

    # ---- parser callbacks ----------------------------------------------
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = set((a.get("class") or "").split())
        skip = False
        if self.skip_depth or tag in SKIP_TAGS or classes & SKIP_CLASSES:
            skip = True
        # unnumbered "References" section without ltx_bibliography class
        if tag in VOID:
            if not skip and not self.skip_depth and tag == "br":
                self.buf.append(" ")
            return
        if skip:
            self.skip_depth += 1
            self.stack.append((tag, True, False))
            return
        if tag == "math":
            alt = a.get("alttext", "")
            self.buf.append(" " + alt + " ")
            self.skip_depth += 1
            self.stack.append((tag, True, False))
            return
        is_heading = tag in HEADING_LEVEL
        if is_heading:
            self.flush()
            level = HEADING_LEVEL[tag]
            if "ltx_title_abstract" in classes:
                # normalise "Abstract." / "ABSTRACT" to a fixed heading
                self.flush()
                self.out.append("## Abstract")
                self.skip_depth += 1
                self.stack.append((tag, True, False))
                return
            elif "ltx_title_document" in classes:
                # document title is dropped; abstract must come first
                self.skip_depth += 1
                self.stack.append((tag, True, False))
                return
            self.heading = (level, [])
        elif tag in ("td", "th"):
            self.buf.append(" | ")
        elif "ltx_note_content" in classes:
            self.buf.append(" (Footnote: ")
            self.stack.append((tag, False, False, "note"))
            return
        elif tag in BLOCK_TAGS:
            self.flush()
        self.stack.append((tag, False, is_heading))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        # pop to matching tag (tolerate sloppy HTML)
        idx = None
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                idx = i
                break
        if idx is None:
            return
        while len(self.stack) > idx:
            entry = self.stack.pop()
            t, skip = entry[0], entry[1]
            if skip:
                self.skip_depth -= 1
                continue
            if len(entry) == 4 and entry[3] == "note":
                self.buf.append(") ")
                continue
            if entry[2] and self.heading is not None:
                level, _ = self.heading
                text = " ".join("".join(self.buf).split())
                self.buf = []
                self.heading = None
                if text:
                    self.out.append("")
                    self.out.append(f"{level} {text}")
            elif t in BLOCK_TAGS:
                self.flush()

    def handle_data(self, data):
        if self.skip_depth:
            return
        self.buf.append(data)

    def result(self):
        self.flush()
        return self.out


REF_HEAD = re.compile(
    r"^#{2,4} (\d+\s+)?(References|Bibliography)\s*$"
    r"|^## (S\d+\s+)?Supplementary( Materials?| Information)?\s*$"
    r"|^## Appendix", re.I)


def convert(raw_html):
    # keep only the article body if present
    m = re.search(r'<article[^>]*class="[^"]*ltx_document[^"]*"[^>]*>(.*)</article>',
                  raw_html, re.S)
    body = m.group(1) if m else raw_html
    conv = Converter()
    conv.feed(body)
    lines = conv.result()
    # tidy: drop anything before "## Abstract"; cut at a References heading
    out, started = [], False
    for ln in lines:
        if not started:
            if ln.strip() == "## Abstract":
                started = True
                out.append(ln)
            continue
        if REF_HEAD.match(ln.strip()):
            break
        out.append(ln)
    if not started:
        raise ValueError("no Abstract heading found")
    text = "\n".join(out)
    text = html.unescape(text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r" +([,.;:)])", r"\1", text)
    text = re.sub(r"\( +", "(", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    # put a blank line before headings, none elsewhere duplicated
    return text.strip() + "\n"


def fetch(arxiv_id):
    url = f"https://arxiv.org/html/{arxiv_id}"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.geturl(), r.read().decode("utf-8", "replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", default=str(ROOT / "items.json"))
    ap.add_argument("--ids", nargs="*")
    ap.add_argument("--out", default=str(ROOT / "papers"))
    ap.add_argument("--from-cache", action="store_true")
    args = ap.parse_args()

    if args.ids:
        ids = args.ids
    else:
        items = json.loads(Path(args.items).read_text(encoding="utf-8"))
        ids = [p["arxiv"] for p in items["papers"]]

    out = Path(args.out)
    cache = out / "html"
    cache.mkdir(parents=True, exist_ok=True)
    manifest_path = out / "MANIFEST.tsv"
    manifest = {}
    if manifest_path.exists():
        for ln in manifest_path.read_text().splitlines()[1:]:
            parts = ln.split("\t")
            if len(parts) == 3:
                manifest[parts[0]] = parts[1:]

    for i, aid in enumerate(ids):
        cpath = cache / f"{aid}.html"
        if args.from_cache or cpath.exists():
            raw = cpath.read_text(encoding="utf-8")
            resolved = manifest.get(aid, ["(cache)", ""])[0]
        else:
            if i:
                time.sleep(3)
            try:
                resolved, raw = fetch(aid)
            except Exception as e:  # no HTML version, network error, ...
                print(f"{aid}\tFETCH FAILED: {e}", file=sys.stderr)
                continue
            cpath.write_text(raw, encoding="utf-8")
        try:
            text = convert(raw)
        except ValueError as e:
            print(f"{aid}\tCONVERT FAILED: {e}", file=sys.stderr)
            continue
        (out / f"{aid}.txt").write_text(text, encoding="utf-8")
        sha = hashlib.sha256(text.encode()).hexdigest()[:16]
        manifest[aid] = [resolved, sha]
        heads = [l for l in text.splitlines() if l.startswith("## ")]
        print(f"{aid}\t{resolved}\t{len(text.split())} words\t{len(heads)} sections",
              file=sys.stderr)

    rows = ["arxiv_id\tresolved_url\tsha256_16"]
    rows += [f"{k}\t{v[0]}\t{v[1]}" for k, v in sorted(manifest.items())]
    manifest_path.write_text("\n".join(rows) + "\n")


if __name__ == "__main__":
    main()
