# AGENTS.md: how agents work in this repo

This is a public research repo: a long-running tree of research about information gaps, agents, and people. Any agent (Claude, Codex, Gemini, others) should read this before changing anything. `CLAUDE.md` points here.

## Start here

1. `tree/STATE.md`: one page. Current stage (摸索 explore / 验证 validate / 交付 deliver), what is decided, what waits for the human, the next step. Read it first, every time.
2. `tree/RESEARCH.md`: the nodes. Read only the branch your task touches. Cite nodes by id, e.g. `B4`.
3. `tree/RESOURCES.md`: evidence. Rows marked 未核实 (unverified) are not facts; re-check before citing.
4. `tree/README.md`: node format, statuses (K known, H hypothesis, U unknown, C contested, F falsified), growth rules.

## What you may do

- Read anything and use it in your work.
- Propose changes by adding an entry to `tree/PROPOSALS.md` (format is in that file). The human accepts or rejects proposals in the weekly review.
- Fix typos and broken links directly.

## What you may not do

- Change node content or status, `tree/STATE.md`, or `decisions/` unless the human said yes in the current conversation.
- Delete a node or a row. A wrong idea gets status F with the reason and date; the history stays.
- Add anything taken from private sources: private chats, personal notes, the private folder, other people's data. A public item that comes from private material needs the human's consent for that item.
- Pass off your own inference as the human's words. Mark who said what.
- Commit or push without the human's OK. A push runs `scripts/check_public.py` through `.githooks/pre-push`. If it fails, fix the content. Never bypass it with `--no-verify`.

## Say what you are working on

So the human can see which chat works on which node, write one line in `claims.md` inside the git-ignored local folder when you start work on a node, and one line when you stop (format is at the top of that file; append only). Then run `python3 scripts/build_site.py --private` to refresh the local board. If the folder is not on your machine, skip this.

The public page (GitHub Pages) is built from `tree/*.md` by `.github/workflows/pages.yml` on every push to `main`; it never shows chats or private content. Preview it locally with `python3 scripts/build_site.py` (writes `docs/index.html`, git-ignored).

## After cloning

```sh
git config core.hooksPath .githooks
```
