"""Build the group-2 audit cards (RUN.md 组 2) -> build/cards.json, and the
step-A report for group 3 (RUN.md 组 3 步骤 A) -> build/step_a.json.

Fixed template, same for every item. No model, no hand-picking.
"""
import os
import re

import b7lib as L

A_MAX, B_MAX, C_MAX = 40, 50, 30


def paper_text(root, arxiv):
    with open(os.path.join(root, "papers", arxiv + ".txt"), encoding="utf-8") as f:
        return f.read()


def anchor_a(abstract):
    for s in abstract:
        if re.search(r"\d", s):
            return L.trunc_words(s, A_MAX)
    return L.trunc_words(abstract[-1], A_MAX) if abstract else ""


def anchor_b(body, proposal, terms):
    """First body sentence hitting the first proposal number found in the body.
    Single-digit integers are tried only after all other numbers."""
    nums = L.numbers_in(proposal)
    ordered = ([n for n in nums if L.is_result_like(n[0])]
               + [n for n in nums if not L.is_result_like(n[0]) and L.is_specific(n[1])]
               + [n for n in nums if not L.is_specific(n[1])])
    pats = [(d, L.num_pattern(n), True) for d, n in ordered]
    pats += [(t, re.compile(r"\b" + re.escape(t) + r"\b", re.I), False) for t in terms]
    for key, pat, is_num in pats:
        for i, (h, s) in enumerate(body):
            if s.count("|") >= 3:  # table rows are not readable prose; skip
                continue
            hits = list(pat.finditer(s))
            if is_num:  # "Figure 6", "GPT-5.4", years do not count as a hit
                hits = [m for m in hits if not L.is_noise(s, m)]
            if hits:
                hit = L.window_around(s, pat, B_MAX)
                parts = [hit]
                budget = B_MAX - len(L.words(hit))
                if i > 0 and body[i - 1][0] == h and len(L.words(body[i - 1][1])) <= budget:
                    parts.insert(0, body[i - 1][1])
                    budget -= len(L.words(body[i - 1][1]))
                if i + 1 < len(body) and body[i + 1][0] == h and len(L.words(body[i + 1][1])) <= budget:
                    parts.append(body[i + 1][1])
                return {"matched": key, "section": h, "text": " ".join(parts)}
    return {"matched": None, "section": None, "text": L.NO_MATCH}


def anchor_c(sections):
    """First sentence of the Limitations section (its subsections included);
    add the second sentence when the first is under 12 words. Cap 30 words.
    Fallback: last paragraph of the last Discussion/Conclusion section."""
    def take(paras):
        sents = []
        for p in paras:
            sents.extend(L.split_sentences(p))
        if not sents:
            return ""
        out = sents[0]
        if len(sents) > 1 and len(L.words(out)) < 12:
            out += " " + sents[1]
        return L.trunc_words(out, C_MAX)

    for i, (h, lvl, paras) in enumerate(sections):
        if re.search(r"limitation", h, re.I):
            allp = list(paras)
            for h2, lvl2, p2 in sections[i + 1:]:
                if lvl2 <= lvl:
                    break
                allp.extend(p2)
            if allp:
                return {"section": h, "text": take(allp)}
    for h, lvl, paras in reversed(sections):
        if re.search(r"discussion|conclusion", h, re.I) and paras:
            return {"section": h, "text": take(paras[-1:])}
    return {"section": None, "text": "（论文没有局限段或讨论段）"}


def locate(n_pat, abstract, body):
    for s in abstract:
        if n_pat.search(s):
            return "abstract", "Abstract", s
    for h, s in body:
        if n_pat.search(s):
            return "body", h, s
    return "not_found", None, None


def main():
    ap = L.arg_root(__doc__)
    args = ap.parse_args()
    root = args.root
    items = L.load_json(os.path.join(root, "items.json"))
    papers = {p["paper_id"]: p for p in items["papers"]}
    cards, step_a = {}, {}
    for it in items["items"]:
        arxiv = papers[it["paper_id"]]["arxiv"]
        text = paper_text(root, arxiv)
        sections = L.parse_paper(text)
        abstract, body = L.abstract_and_body(sections)
        prop = it["proposal_zh"]
        a = anchor_a(abstract)
        b = anchor_b(body, prop, it.get("anchor_terms_en", []))
        c = anchor_c(sections)
        anchors_text = " ".join([a, b["text"], c["text"]])
        total = len(L.words(a)) + (0 if b["matched"] is None else len(L.words(b["text"]))) + len(L.words(c["text"]))

        prop_nums = L.numbers_in(prop)
        left = []
        for disp, n in prop_nums:
            pat = L.num_word_pattern(n)
            in_paper = bool(pat.search(text))
            left.append(disp if in_paper else disp + "（" + L.NOT_IN_PAPER + "）")
        left += L.find_qualifiers_zh(prop)
        right = [d for d, _ in L.numbers_in(anchors_text)] + L.find_qualifiers_en(anchors_text)

        cards[it["item_id"]] = {
            "item_id": it["item_id"],
            "title_zh": it["title_zh"],
            "proposal_zh": prop,
            "cite": it["cite"],
            "anchor_a": a,
            "anchor_b": b["text"],
            "anchor_b_section": b["section"],
            "anchor_c": c["text"],
            "anchor_c_section": c["section"],
            "anchor_words": total,
            "col3_proposal": left,
            "col3_anchor": right,
        }

        rep = []
        for disp, n in prop_nums:
            where, sec, sent = locate(L.num_word_pattern(n), abstract, body)
            rep.append({"token": disp, "kind": "number", "where": where,
                        "section": sec, "sentence": sent})
        for q in L.find_qualifiers_zh(prop):
            rep.append({"token": q, "kind": "qualifier_zh", "where": "needs_reading",
                        "section": None, "sentence": None})
        step_a[it["item_id"]] = rep

    L.dump_json(cards, os.path.join(root, "build", "cards.json"))
    L.dump_json(step_a, os.path.join(root, "build", "step_a.json"))
    over = [k for k, v in cards.items() if v["anchor_words"] > 120]
    nob = [k for k, v in cards.items() if v["anchor_b"] == L.NO_MATCH]
    print("cards:", len(cards), "| over 120 words:", over or "none", "| [B] no match:", nob or "none")


if __name__ == "__main__":
    main()
