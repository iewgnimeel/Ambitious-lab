#!/usr/bin/env python3
"""Zero-dependency public-repo privacy gate for Ambitious-lab.

Scans every text file that git would publish (`git ls-files --cached --others --exclude-standard`)
and blocks commits/pushes that contain local paths, emails, private tool links, personal IDs /
phones / birth datetimes, references into `private/`, or terms from `private/deny_terms.txt`.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import subprocess
import sys
import tempfile

SCRIPT_PATH = Path(__file__).resolve()
DEFAULT_ROOT = SCRIPT_PATH.parent.parent

ALLOW_MARKER = "check_public: allow"
MASK = "***"
MAX_EXCERPT = 80

ALLOWED_EMAIL_EXACT = {"noreply@anthropic.com"}
ALLOWED_EMAIL_SUFFIXES = ("@users.noreply.github.com",)

# Common non-email retina asset suffixes like icon@2x.png
RETINA_ASSET_RE = re.compile(r"^[1-4]x\.(?:png|jpe?g|webp|gif|svg|avif)$", re.IGNORECASE)

_PATH_TAIL = r"[^\s\"'`<>()\[\]{}，。；、）】]*"

ABS_PATH_RE = re.compile(
    rf"(?:"
    rf"(?<![A-Za-z0-9._-])/Users/{_PATH_TAIL}"
    rf"|(?<![A-Za-z0-9._-])/home/{_PATH_TAIL}"
    rf"|(?<![A-Za-z0-9._~-])~/{_PATH_TAIL}"
    rf"|(?i:file://){_PATH_TAIL}"
    rf"|(?<![A-Za-z0-9._-])/private/tmp(?:/{_PATH_TAIL}|\b)"
    rf"|(?<![A-Za-z0-9._-])/var/folders(?:/{_PATH_TAIL}|\b)"
    rf")"
)

EMAIL_RE = re.compile(
    r"(?<![A-Za-z0-9._%+-])"
    r"[A-Za-z0-9._%+-]+@"
    r"(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+"
    r"[A-Za-z]{2,}"
    r"(?![A-Za-z0-9-])"
)

PRIVATE_LINK_RE = re.compile(
    rf"(?:t3-thread://|(?:https?://)?(?:www\.)?claude\.ai/(?:artifacts?|chat|code)/){_PATH_TAIL}",
    re.IGNORECASE,
)

MALAYSIAN_IC_RE = re.compile(
    r"(?<!\d-)(?<![\dA-Za-z])\d{6}-\d{2}-\d{4}(?![\dA-Za-z])(?!-\d)"
)

PHONE_PATTERNS = (
    # +60 international format (mobile or landline, with optional (0), spaces, hyphens)
    re.compile(r"(?<!\d)\+60(?:[\s-]?\(0\))?[\s-]?\d(?:[\s-]?\d){7,10}(?!\d)"),
    # Local Malaysian mobile 01x-xxxxxxx / 01x xxx xxxx / (01x) xxx-xxxx
    re.compile(
        r"(?<!\d-)(?<![\dA-Za-z])"
        r"(?:01\d[-\s]|\(01\d\)[-\s]?)"
        r"(?:\d{3,4}[-\s]?\d{4}|\d{4}[-\s]\d{3})"
        r"(?![\dA-Za-z])"
    ),
    # Bare 10-11 digit 01x directly next to a phone label
    re.compile(
        r"(?:phone|tel|mobile|whatsapp|hp|手机|电话|联络|联系)"
        r"[\s:：()（）]{1,8}(01\d{8,9})(?![\dA-Za-z])",
        re.IGNORECASE,
    ),
)

_BIRTH_KW = (
    r"(?:出生|生辰|八字|命盘|紫微(?:斗数)?"
    r"|(?<![A-Za-z])(?:birth(?:day|date|time|\s*date|\s*time)?|dob|born)(?![A-Za-z]))"
)
_MONTH_EN = (
    r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
    r"Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
)
_BIRTH_DATE = (
    r"(?:"
    r"(?<!\d)(?:19|20)\d{2}[-/.](?:0?[1-9]|1[0-2])[-/.](?:0?[1-9]|[12]\d|3[01])"
    r"(?:[T\s]+(?:[01]?\d|2[0-3]):[0-5]\d(?::[0-5]\d)?(?:\s*[APap][Mm])?|\s*[子丑寅卯辰巳午未申酉戌亥]时)?(?!\d)"
    r"|(?<!\d)(?:0?[1-9]|[12]\d|3[01])[-/.](?:0?[1-9]|1[0-2])[-/.](?:19|20)\d{2}"
    r"(?:[\s,]+(?:[01]?\d|2[0-3]):[0-5]\d(?:\s*[APap][Mm])?)?(?!\d)"
    r"|(?<!\d)(?:19|20)\d{2}\s*年\s*(?:0?[1-9]|1[0-2])\s*月\s*(?:0?[1-9]|[12]\d|3[01])\s*[日号]"
    r"(?:\s*(?:(?:[01]?\d|2[0-3])\s*[点时:]\s*(?:[0-5]?\d\s*分?)?|[子丑寅卯辰巳午未申酉戌亥]时))?"
    rf"|{_MONTH_EN}\s+(?:0?[1-9]|[12]\d|3[01])(?:st|nd|rd|th)?,?\s+(?:19|20)\d{{2}}"
    r"(?:\s+(?:[01]?\d|2[0-3]):[0-5]\d(?:\s*[APap][Mm])?)?"
    rf"|(?<!\d)(?:0?[1-9]|[12]\d|3[01])\s+{_MONTH_EN}\s+(?:19|20)\d{{2}}"
    r"|(?<!\d)(?:19\d{2}|20[0-2]\d)(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])"
    r"(?:[\sT]?(?:[01]\d|2[0-3]):?[0-5]\d)?(?!\d)"
    r")"
)
BIRTH_AFTER_KW_RE = re.compile(rf"{_BIRTH_KW}[^|\n]{{0,24}}?({_BIRTH_DATE})", re.IGNORECASE)
BIRTH_BEFORE_KW_RE = re.compile(rf"({_BIRTH_DATE})[\s,()（）的于\-]{{0,10}}{_BIRTH_KW}", re.IGNORECASE)

PRIVATE_PATH_RE = re.compile(
    rf"(?:"
    rf"(?:\.\./)+private(?:/{_PATH_TAIL}|\b)"
    rf"|(?<![A-Za-z0-9_-])\./private(?:/{_PATH_TAIL}|\b)"
    rf"|(?<![A-Za-z0-9_-])private/(?!tmp(?:/|\b)){_PATH_TAIL}"
    rf")"
)

PENDING_CONSENT_RE = re.compile(r"公开\*?\*?\s*[:：]\s*\*?\*?待确认")


@dataclass(frozen=True)
class Finding:
    severity: str  # "FAIL" or "WARN"
    path: str
    line: int
    rule: str
    excerpt: str


@dataclass(frozen=True)
class ScanReport:
    findings: list[Finding]
    notices: list[str]
    scanned_files: int

    @property
    def fails(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "FAIL"]

    @property
    def warns(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "WARN"]

    @property
    def exit_code(self) -> int:
        return 1 if self.fails else 0


def _merge_spans(spans: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not spans:
        return []
    ordered = sorted(spans)
    merged = [ordered[0]]
    for start, end in ordered[1:]:
        prev_start, prev_end = merged[-1]
        if start <= prev_end:
            merged[-1] = (prev_start, max(prev_end, end))
        else:
            merged.append((start, end))
    return merged


def _build_excerpt(
    line: str,
    mask_spans: list[tuple[int, int]],
    focus_span: tuple[int, int],
    max_len: int = MAX_EXCERPT,
) -> str:
    """Replace all sensitive spans on `line` with `***` and clip around `focus_span` to <= max_len."""
    merged = _merge_spans(mask_spans)
    parts: list[str] = []
    cursor = 0
    focus_pos = 0
    focus_found = False

    for start, end in merged:
        parts.append(line[cursor:start])
        if not focus_found and focus_span[0] <= end and focus_span[1] >= start:
            focus_pos = sum(len(p) for p in parts)
            focus_found = True
        parts.append(MASK)
        cursor = end
    parts.append(line[cursor:])

    if not focus_found:
        # Focus span wasn't masked (e.g. WARN marker); compute shifted index.
        shift = 0
        for start, end in merged:
            if end <= focus_span[0]:
                shift += len(MASK) - (end - start)
        focus_pos = max(0, focus_span[0] + shift)

    masked = "".join(parts).replace("\t", " ")
    leading_ws = len(masked) - len(masked.lstrip())
    masked = masked.strip()
    focus_pos = max(0, focus_pos - leading_ws)

    if len(masked) <= max_len:
        return masked

    half = max_len // 2
    start = max(0, focus_pos - half)
    end = start + max_len
    if end > len(masked):
        end = len(masked)
        start = max(0, end - max_len)

    prefix = "..." if start > 0 else ""
    suffix = "..." if end < len(masked) else ""
    inner_start = start + len(prefix)
    inner_end = end - len(suffix)
    return f"{prefix}{masked[inner_start:inner_end]}{suffix}"


def _load_deny_terms(root: Path) -> tuple[re.Pattern[str] | None, str | None]:
    deny_file = root / "private" / "deny_terms.txt"
    if not deny_file.is_file():
        return None, "NOTICE  private/deny_terms.txt not found; skipping custom deny-list check."

    terms_by_lower: dict[str, str] = {}
    try:
        raw_lines = deny_file.read_text(encoding="utf-8-sig").splitlines()
    except OSError as exc:
        return None, f"NOTICE  could not read private/deny_terms.txt ({exc}); skipping custom deny-list check."

    for raw in raw_lines:
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        terms_by_lower.setdefault(stripped.lower(), stripped)

    if not terms_by_lower:
        return None, None

    ordered = sorted(terms_by_lower.values(), key=len, reverse=True)
    pattern = re.compile("|".join(re.escape(t) for t in ordered), re.IGNORECASE)
    return pattern, None


def _git_published_files(root: Path) -> list[str]:
    proc = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=root,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(f"git ls-files failed (exit {proc.returncode}): {err}")
    raw = proc.stdout.decode("utf-8", errors="surrogateescape")
    return [entry for entry in raw.split("\0") if entry]


def _check_private_ignored(root: Path) -> bool:
    proc = subprocess.run(
        ["git", "check-ignore", "-q", "private/x"],
        cwd=root,
        capture_output=True,
        check=False,
    )
    return proc.returncode == 0


def _read_text_file(path: Path) -> str | None:
    try:
        raw = path.read_bytes()
    except OSError:
        return None
    if b"\x00" in raw:
        return None
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return None


def _is_allowed_email(addr: str) -> bool:
    lower = addr.lower()
    if lower in ALLOWED_EMAIL_EXACT:
        return True
    if any(lower.endswith(suffix) for suffix in ALLOWED_EMAIL_SUFFIXES):
        return True
    domain = lower.split("@", 1)[1]
    if RETINA_ASSET_RE.match(domain):
        return True
    return False


def _scan_line(
    rel_path: str,
    line_no: int,
    line: str,
    deny_re: re.Pattern[str] | None,
) -> list[Finding]:
    if ALLOW_MARKER in line:
        return []

    rule_spans: dict[str, list[tuple[int, int]]] = {}

    def add(rule: str, span: tuple[int, int]) -> None:
        rule_spans.setdefault(rule, []).append(span)

    for m in ABS_PATH_RE.finditer(line):
        add("abs_path", m.span())

    for m in EMAIL_RE.finditer(line):
        if not _is_allowed_email(m.group(0)):
            add("email", m.span())

    for m in PRIVATE_LINK_RE.finditer(line):
        add("private_link", m.span())

    for m in MALAYSIAN_IC_RE.finditer(line):
        add("malaysian_ic", m.span())

    for pat in PHONE_PATTERNS:
        for m in pat.finditer(line):
            span = m.span(1) if m.lastindex else m.span()
            add("phone_number", span)

    for pat in (BIRTH_AFTER_KW_RE, BIRTH_BEFORE_KW_RE):
        for m in pat.finditer(line):
            add("birth_datetime", m.span(1))

    if Path(rel_path).name != ".gitignore":
        for m in PRIVATE_PATH_RE.finditer(line):
            add("private_path", m.span())

    if deny_re is not None:
        for m in deny_re.finditer(line):
            add("deny_term", m.span())

    all_fail_spans = [span for spans in rule_spans.values() for span in spans]

    findings: list[Finding] = []
    for rule, spans in rule_spans.items():
        excerpt = _build_excerpt(line, all_fail_spans, spans[0])
        findings.append(Finding("FAIL", rel_path, line_no, rule, excerpt))

    warn_match = PENDING_CONSENT_RE.search(line)
    if warn_match:
        excerpt = _build_excerpt(line, all_fail_spans, warn_match.span())
        findings.append(Finding("WARN", rel_path, line_no, "pending_consent", excerpt))

    return findings


def scan_repo(root: Path, skip_paths: set[Path] | None = None) -> ScanReport:
    root = root.resolve()
    skip_resolved = {p.resolve() for p in (skip_paths or set())}
    findings: list[Finding] = []
    notices: list[str] = []

    if not _check_private_ignored(root):
        findings.append(
            Finding(
                "FAIL",
                ".gitignore",
                0,
                "private_ignored",
                "private/ is NOT ignored by git (git check-ignore -q private/x failed)",
            )
        )

    deny_re, notice = _load_deny_terms(root)
    if notice:
        notices.append(notice)

    try:
        rel_paths = _git_published_files(root)
    except RuntimeError as exc:
        findings.append(Finding("FAIL", ".", 0, "git_error", str(exc)[:MAX_EXCERPT]))
        return ScanReport(findings=findings, notices=notices, scanned_files=0)

    scanned_files = 0
    for rel_path in rel_paths:
        if rel_path == "private" or rel_path.startswith("private/"):
            findings.append(
                Finding(
                    "FAIL",
                    f"private/{MASK}",
                    0,
                    "private_tracked",
                    "tracked/unignored file inside private/ would be published",
                )
            )
            continue

        abs_path = (root / rel_path).resolve()
        if abs_path in skip_resolved:
            continue
        if not abs_path.is_file():
            continue

        text = _read_text_file(abs_path)
        if text is None:
            continue

        scanned_files += 1
        for line_no, line in enumerate(text.splitlines(), start=1):
            findings.extend(_scan_line(rel_path, line_no, line, deny_re))

    return ScanReport(findings=findings, notices=notices, scanned_files=scanned_files)


def format_report(report: ScanReport) -> str:
    lines: list[str] = []
    lines.extend(report.notices)

    for f in report.findings:
        lines.append(f"{f.severity}  {f.path}:{f.line}  {f.rule}  {f.excerpt}")

    warns = report.warns
    if warns:
        locations = ", ".join(f"{w.path}:{w.line}" for w in warns)
        lines.append(f"WARN_SUMMARY  {len(warns)} pending consent (公开: 待确认): {locations}")

    status = "FAIL" if report.fails else "PASS"
    lines.append(
        f"SUMMARY  {status}  scanned={report.scanned_files}  "
        f"fails={len(report.fails)}  warns={len(warns)}"
    )
    return "\n".join(lines)


def _git(cwd: Path, *args: str) -> None:
    proc = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {proc.stderr.strip()}")


def run_self_test() -> int:
    try:
        # 1. Clean + WARN + allow-list + allowed emails + binary skip
        with tempfile.TemporaryDirectory(prefix="check_public_test_") as tmp:
            repo = Path(tmp)
            _git(repo, "init", "-q")
            (repo / ".gitignore").write_text("private/\n", encoding="utf-8")
            (repo / "private").mkdir()
            (repo / "private" / "deny_terms.txt").write_text(
                "# Secret test terms\nSecretCodenameAlpha\n机密代号甲\n",
                encoding="utf-8",
            )
            # Must never be scanned because private/ is gitignored
            (repo / "private" / "secret.md").write_text(
                "/Users/should_not_scan/file.txt\n900101-14-5678\n",
                encoding="utf-8",
            )
            (repo / "clean.md").write_text(
                "# Clean public note\n"
                "Co-Authored-By: Claude <noreply@anthropic.com>\n"
                "Author: dev <12345+dev@users.noreply.github.com>\n"
                "Public URL: https://example.com/users/profile and https://example.com/home/index\n"
                "Retina asset: hero@2x.png\n"
                "| 2026-12-18 | 讨论了八字排盘校验规则 |\n"
                "Doc example: /Users/example/path  <!-- check_public: allow -->\n"
                "Doc example: alice@example.com  # check_public: allow\n"
                "Doc example: private/example.md  # check_public: allow\n",
                encoding="utf-8",
            )
            (repo / "pending.md").write_text(
                "# Draft node\n"
                "- 公开: 待确认\n",
                encoding="utf-8",
            )
            (repo / "binary.bin").write_bytes(b"\x89PNG\r\n\x1a\n\x00/Users/leak/bin\x00")

            clean_report = scan_repo(repo)
            clean_output = format_report(clean_report)
            assert clean_report.exit_code == 0, f"Expected clean+warn exit 0, got:\n{clean_output}"
            assert len(clean_report.fails) == 0, f"Expected 0 fails, got:\n{clean_output}"
            assert len(clean_report.warns) == 1, f"Expected 1 warn, got:\n{clean_output}"
            assert clean_report.warns[0].path == "pending.md"
            assert clean_report.warns[0].line == 2
            assert "pending.md:2" in clean_output

            # 2. Add one fixture file per FAIL rule
            fixtures = {
                "fail_abs_path.md": (
                    "mac: /Users/alice/Documents/secret.md\n"
                    "linux: /home/bob/notes.txt\n"
                    "tilde: ~/Downloads/personal.csv\n"
                    "uri: file:///Users/alice/x.txt\n"
                    "tmp: /private/tmp/scratch_123\n"
                    "var: /var/folders/ab/cd123/T/out\n"
                ),
                "fail_email.md": (
                    "Personal: alice.tan@example.com\n"
                    "Allowed: noreply@anthropic.com\n"
                    "Allowed2: 99+gh@users.noreply.github.com\n"
                ),
                "fail_private_link.md": (
                    "Thread: t3-thread://0f40ea26-6c01-4002-bf33-ea6f20c1852a\n"
                    "Artifact: https://claude.ai/artifact/art-secret-999\n"
                    "Chat: https://claude.ai/chat/chat-secret-888\n"
                    "Code: https://claude.ai/code/code-secret-777\n"
                ),
                "fail_ic.md": (
                    "IC: 900101-14-5678\n"
                    "身份证910202-10-4321\n"
                ),
                "fail_phone.md": (
                    "Intl: +60 12-345 6789\n"
                    "Intl2: +601112345678\n"
                    "Local: 012-3456789\n"
                    "Local2: 011-1234 5678\n"
                ),
                "fail_birth.md": (
                    "出生: 1990-05-14 08:30\n"
                    "生辰：1992年3月18日 寅时\n"
                    "八字 1989/11/02 14:20\n"
                    "命盘 (1991-08-09 06:00)\n"
                    "Date of birth: 1990-05-14 08:30\n"
                ),
                "fail_private_path.md": (
                    "See private/diary.md for details\n"
                    "Backlink: ../private/chart.json\n"
                    "Folder: ../private\n"
                ),
                "fail_deny_term.md": (
                    "Case test: secretcodenamealpha leaked here\n"
                    "Chinese term: 这里提到了机密代号甲内容\n"
                ),
            }
            for name, content in fixtures.items():
                (repo / name).write_text(content, encoding="utf-8")

            fail_report = scan_repo(repo)
            fail_output = format_report(fail_report)
            assert fail_report.exit_code == 1, f"Expected exit 1, got:\n{fail_output}"

            got = {(f.path, f.line, f.rule) for f in fail_report.fails}
            expected = {
                ("fail_abs_path.md", 1, "abs_path"),
                ("fail_abs_path.md", 2, "abs_path"),
                ("fail_abs_path.md", 3, "abs_path"),
                ("fail_abs_path.md", 4, "abs_path"),
                ("fail_abs_path.md", 5, "abs_path"),
                ("fail_abs_path.md", 6, "abs_path"),
                ("fail_email.md", 1, "email"),
                ("fail_private_link.md", 1, "private_link"),
                ("fail_private_link.md", 2, "private_link"),
                ("fail_private_link.md", 3, "private_link"),
                ("fail_private_link.md", 4, "private_link"),
                ("fail_ic.md", 1, "malaysian_ic"),
                ("fail_ic.md", 2, "malaysian_ic"),
                ("fail_phone.md", 1, "phone_number"),
                ("fail_phone.md", 2, "phone_number"),
                ("fail_phone.md", 3, "phone_number"),
                ("fail_phone.md", 4, "phone_number"),
                ("fail_birth.md", 1, "birth_datetime"),
                ("fail_birth.md", 2, "birth_datetime"),
                ("fail_birth.md", 3, "birth_datetime"),
                ("fail_birth.md", 4, "birth_datetime"),
                ("fail_birth.md", 5, "birth_datetime"),
                ("fail_private_path.md", 1, "private_path"),
                ("fail_private_path.md", 2, "private_path"),
                ("fail_private_path.md", 3, "private_path"),
                ("fail_deny_term.md", 1, "deny_term"),
                ("fail_deny_term.md", 2, "deny_term"),
            }
            assert got == expected, f"Mismatch:\n  missing={expected - got}\n  extra={got - expected}\n{fail_output}"

            # Verify masking & excerpt length <= 80
            for f in fail_report.findings:
                assert len(f.excerpt) <= MAX_EXCERPT, f"Excerpt too long ({len(f.excerpt)}): {f.excerpt}"
            must_be_masked = [
                "alice",
                "bob",
                "personal.csv",
                "scratch_123",
                "cd123",
                "alice.tan@example.com",
                "0f40ea26",
                "art-secret-999",
                "chat-secret-888",
                "code-secret-777",
                "900101-14-5678",
                "910202-10-4321",
                "345 6789",
                "12345678",
                "3456789",
                "1990-05-14",
                "1992年3月18日",
                "1989/11/02",
                "1991-08-09",
                "diary.md",
                "chart.json",
                "secretcodenamealpha",
                "机密代号甲",
            ]
            for secret in must_be_masked:
                assert secret not in fail_output, f"Unmasked secret leaked in output: {secret!r}\n{fail_output}"

        # 3. Missing deny_terms.txt prints notice and still passes
        with tempfile.TemporaryDirectory(prefix="check_public_nodeny_") as tmp:
            repo = Path(tmp)
            _git(repo, "init", "-q")
            (repo / ".gitignore").write_text("private/\n", encoding="utf-8")
            (repo / "README.md").write_text("Public hello\n", encoding="utf-8")
            rep = scan_repo(repo)
            out = format_report(rep)
            assert rep.exit_code == 0, f"Expected exit 0 when deny_terms missing:\n{out}"
            assert any("deny_terms.txt" in n for n in rep.notices), f"Expected missing notice:\n{out}"

        # 4. Sanity check fails if private/ is not ignored
        with tempfile.TemporaryDirectory(prefix="check_public_noignore_") as tmp:
            repo = Path(tmp)
            _git(repo, "init", "-q")
            (repo / ".gitignore").write_text("*.log\n", encoding="utf-8")
            (repo / "README.md").write_text("Public hello\n", encoding="utf-8")
            rep = scan_repo(repo)
            out = format_report(rep)
            assert rep.exit_code == 1, f"Expected exit 1 when private/ not ignored:\n{out}"
            assert any(f.rule == "private_ignored" for f in rep.fails), f"Expected private_ignored:\n{out}"

    except AssertionError as exc:
        print(f"FAIL  self-test assertion failed: {exc}")
        return 1
    except Exception as exc:
        print(f"FAIL  self-test error: {exc}")
        return 1

    print("PASS  check_public.py self-test passed (clean, warn, allow-list, all 7 fail rules, masking, missing deny-list, ignore sanity)")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check files git would publish for private leaks.")
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run built-in self-test in a temporary git repo and exit.",
    )
    args = parser.parse_args(argv)

    if args.self_test:
        return run_self_test()

    report = scan_repo(DEFAULT_ROOT, skip_paths={SCRIPT_PATH})
    print(format_report(report))
    return report.exit_code


if __name__ == "__main__":
    raise SystemExit(main())
