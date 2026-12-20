#!/usr/bin/env python3
"""Mechanical README audit for the hot-readme skill.

Checks structure, visible placeholders, relative links, badge count, and first
code-block placement. It does not judge meaning, run commands, or access the
network. Exit codes: 0 = no failures, 1 = at least one failure, 2 = usage error.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

MAX_BADGES = 4
MAX_LINES_WARNING = 450
MAX_NONBLANK_WARNING = 350
FIRST_CODE_RATIO = 3
FIRST_H2_LATE = 60

FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})(.*)$")
HEADING_RE = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
REFDEF_RE = re.compile(r"^\s{0,3}\[([^\]\n]+)\]:\s*(\S+)")
INLINE_CODE_RE = re.compile(r"(`+)(.+?)\1")
HTML_IMG_RE = re.compile(r"<img\b[^>]*>", re.IGNORECASE)
HTML_A_RE = re.compile(r"<a\b[^>]*\bhref\s*=\s*[\"']([^\"']+)[\"'][^>]*>", re.IGNORECASE)
ATTR_SRC_RE = re.compile(r"\bsrc\s*=\s*[\"']([^\"']+)[\"']", re.IGNORECASE)
ATTR_ALT_RE = re.compile(r"\balt\s*=\s*[\"']([^\"']*)[\"']", re.IGNORECASE)

QUICKSTART_HEADING_RE = re.compile(
    r"quick\s*start|get(?:ting)?\s+started|install|setup|set\s+up|download|"
    r"(?:^|\b)run(?:ning)?\b|usage|use\s+it|try\s+it|start\s+here|"
    r"快速开始|安装|上手|下载|运行|使用",
    re.IGNORECASE,
)
DOCS_HEADING_RE = re.compile(
    r"docs|documentation|reference|guides|learn\s+more|文档|参考资料",
    re.IGNORECASE,
)
LICENSE_RE = re.compile(r"\b(?:licen[cs]e|licensed|licensing)\b|许可证|许可协议", re.IGNORECASE)

COMMAND_RES = [
    re.compile(p, re.IGNORECASE)
    for p in (
        r"\b(?:npm|pnpm|yarn|bun)\s+(?:install|i|add|create|dlx)\b",
        r"\b(?:npx|bunx|pnpx|uvx)\b",
        r"\b(?:pip|pip3|pipx|uv)\s+(?:install|add|sync|run|tool\s+install)\b",
        r"\b(?:python3?|node)\s+-m\s+\w+",
        r"\bcargo\s+(?:install|add|run|build)\b",
        r"\bgo\s+(?:install|run|get)\b",
        r"\bbrew\s+install\b",
        r"\b(?:apt|apt-get|dnf|yum|apk)\s+install\b",
        r"\b(?:curl|wget)\b.+\|\s*(?:sh|bash|zsh)\b",
        r"\bgit\s+clone\b",
        r"\bdocker\s+(?:run|compose|build)\b",
        r"\bcp\s+-[rR]\b",
        r"\bln\s+-s\b",
        r"\b(?:python3?|node|ruby|perl|php)\s+[\w./-]+\.(?:py|js|mjs|cjs|ts|rb|pl|php)\b",
        r"\b(?:go\s+run|deno\s+run|java\s+-jar)\b",
    )
]

PLACEHOLDER_RES = [
    (re.compile(p, re.IGNORECASE), label)
    for p, label in (
        (r"\bTODO\b", "TODO"),
        (r"\bTBD\b", "TBD"),
        (r"\bFIXME\b", "FIXME"),
        (r"lorem\s+ipsum", "Lorem ipsum"),
        (r"example\.com", "example.com"),
        (r"\bYOUR[-_][A-Z0-9]", "YOUR-*"),
        (r"\byour[-_](?:org|project|name|company|repo|username)\b", "your-*"),
        (r"<\s*insert\b", "<insert"),
        (r"\[\s*insert\b", "[insert"),
        (r"\bplaceholder\b", "placeholder"),
        (r"待补充|待填写|占位符", "Chinese placeholder"),
    )
]

TEMPLATE_RES = [
    (
        re.compile(
            r"<\s*(?:One sentence|Primary install|Optional: up to|Prerequisite|"
            r"One real result|Three to (?:six|eight)|Real question|Direct answer|"
            r"Link to CONTRIBUTING|How to run the tests|Permissions, data|"
            r"Replace the bracketed)",
            re.IGNORECASE,
        ),
        "template guidance",
    ),
    (re.compile(r"^#{1,6}\s+<Name>\s*$", re.IGNORECASE), "template heading"),
]

LOCAL_PATH_RE = re.compile(r"(?:^|[\s\"'`(])(/(?:home|Users)/[^\s\"'`)]+|[A-Za-z]:\\Users\\[^\s\"'`)]+)")
TODO_AUTHOR_RE = re.compile(r"^\s*TODO\(author\)\s*:", re.IGNORECASE)
TODO_ANY_RE = re.compile(r"\b(?:TODO|TBD|FIXME)\b", re.IGNORECASE)

BADGE_HOSTS = (
    "img.shields.io",
    "shields.io",
    "badgen.net",
    "badge.fury.io",
    "badge.buildkite.com",
    "codecov.io",
    "coveralls.io",
    "travis-ci.",
    "circleci.com",
    "api.netlify.com",
    "app.netlify.com",
    "github.com/badges",
    "opencollective.com",
    "trendshift.io",
)
BADGE_PATH_RE = re.compile(
    r"badge\.svg|/badge/|badge\?|/badges/|/workflows/.*/badge|/actions/workflows/",
    re.IGNORECASE,
)
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".avif", ".bmp", ".ico"}


def norm_heading(text: str) -> str:
    text = re.sub(r"[`*_~\[\]()#]", "", text)
    return re.sub(r"\s+", " ", text).strip().casefold()


def is_heading_line(line: str):
    return HEADING_RE.match(line)


def make_finding(code: str, message: str, line=None):
    return {"code": code, "message": message, "line": line}


def strip_comments_line(line: str, state: dict, lineno: int, findings: dict):
    """Remove HTML comments outside code fences while preserving visible text."""
    out = []
    pos = 0
    while pos < len(line):
        if state["in_comment"]:
            end = line.find("-->", pos)
            if end == -1:
                state["buf"].append(line[pos:])
                return "".join(out)
            state["buf"].append(line[pos:end])
            close_comment(state, lineno, findings)
            state["in_comment"] = False
            pos = end + 3
        else:
            start = line.find("<!--", pos)
            if start == -1:
                out.append(line[pos:])
                break
            out.append(line[pos:start])
            state["in_comment"] = True
            state["start_line"] = lineno
            state["buf"] = []
            pos = start + 4
    return "".join(out)


def close_comment(state: dict, lineno: int, findings: dict):
    content = "\n".join(state["buf"])
    if TODO_ANY_RE.search(content):
        if TODO_AUTHOR_RE.match(content):
            findings["todo_count"] += 1
            one_line = " ".join(content.split())
            if len(one_line) > 140:
                one_line = one_line[:137] + "..."
            findings["warnings"].append(
                make_finding(
                    "TODO_FOR_AUTHOR",
                    f"author TODO remains: {one_line}",
                    state["start_line"],
                )
            )
        else:
            findings["fails"].append(
                make_finding(
                    "UNMARKED_TODO_COMMENT",
                    "TODO/TBD/FIXME in an HTML comment must use "
                    "'<!-- TODO(author): ... -->'",
                    state["start_line"],
                )
            )
    state["buf"] = []


def relative_parts(target: str):
    target = target.strip()
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1].strip()
    return target


def is_external(target: str) -> bool:
    return bool(SCHEME_RE.match(target)) or target.startswith("//")


def is_badge_url(url: str) -> bool:
    lower = url.lower()
    if any(host in lower for host in BADGE_HOSTS):
        return True
    return bool(BADGE_PATH_RE.search(lower))


def extract_inline_targets(line: str):
    """Yield (kind, text, target) for inline Markdown images and links."""
    idx = 0
    while True:
        marker = line.find("](", idx)
        if marker == -1:
            break
        depth = 1
        open_pos = -1
        k = marker - 1
        while k >= 0:
            ch = line[k]
            if ch == "]":
                depth += 1
            elif ch == "[":
                depth -= 1
                if depth == 0:
                    open_pos = k
                    break
            k -= 1
        if open_pos == -1:
            idx = marker + 2
            continue
        is_image = open_pos > 0 and line[open_pos - 1] == "!"
        text = line[open_pos + 1 : marker]
        pos = marker + 2
        while pos < len(line) and line[pos] in " \t":
            pos += 1
        if pos < len(line) and line[pos] == "<":
            end = line.find(">", pos + 1)
            if end == -1:
                target = line[pos + 1 :].strip()
                pos = len(line)
            else:
                target = line[pos + 1 : end].strip()
                pos = end + 1
        else:
            start = pos
            paren = 0
            while pos < len(line):
                ch = line[pos]
                if ch == "\\":
                    pos += 2
                    continue
                if ch == "(":
                    paren += 1
                elif ch == ")":
                    if paren == 0:
                        break
                    paren -= 1
                elif ch in " \t" and paren == 0:
                    break
                pos += 1
            target = line[start:pos].strip()
        close = line.find(")", pos)
        yield ("image" if is_image else "link"), text, target
        idx = close + 1 if close != -1 else marker + 2


def extract_pairs_from_html(line: str):
    for match in HTML_IMG_RE.finditer(line):
        tag = match.group(0)
        src = ATTR_SRC_RE.search(tag)
        if src:
            alt = ATTR_ALT_RE.search(tag)
            yield "image", (alt.group(1) if alt else ""), src.group(1)
    for match in HTML_A_RE.finditer(line):
        yield "link", "", match.group(1)


def find_tagline(headings, visible_map, code_ranges, total_lines):
    h1 = next((h for h in headings if h["level"] == 1), None)
    if h1 is None:
        return None
    heading_lines = {h["line"] for h in headings}
    first_code = min((s for s, _ in code_ranges), default=None)
    start = h1["line"] + 1
    stop = min(total_lines, h1["line"] + 30)
    for lineno in range(start, stop + 1):
        if lineno in heading_lines:
            break
        if first_code is not None and lineno >= first_code:
            break
        text = visible_map.get(lineno, "").strip()
        if not text:
            continue
        clean = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
        clean = re.sub(r"<[^>]+>", "", clean)
        clean = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", clean)
        clean = re.sub(r"[#>*_`~|]", " ", clean)
        clean = re.sub(r"^\s*[-+]\s+", "", clean).strip()
        if not clean:
            continue
        words = re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.-]*", clean)
        cjk = re.findall(r"[\u3400-\u9fff]", clean)
        if len(words) >= 3 or len(cjk) >= 6:
            return {"line": lineno, "text": clean, "words": len(words), "cjk": len(cjk)}
    return None


def audit(path: Path, max_badges: int):
    raw = path.read_text(encoding="utf-8", errors="replace")
    lines = raw.splitlines()
    if not lines:
        lines = [""]
    base_dir = path.resolve().parent

    fails = []
    warnings = []
    state = {"in_comment": False, "start_line": 0, "buf": []}
    findings = {"fails": fails, "warnings": warnings, "todo_count": 0}

    code_blocks = []
    visible_map = {}
    headings = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    fence_start = 0
    fence_lang = ""
    fence_buf = []
    all_scan_lines = []  # (lineno, text, in_code) for placeholder/local-path scanning

    for lineno, line in enumerate(lines, 1):
        if in_fence:
            close = FENCE_RE.match(line)
            if (
                close
                and close.group(1)[0] == fence_char
                and len(close.group(1)) >= fence_len
                and close.group(2).strip() == ""
            ):
                code_blocks.append(
                    {
                        "start": fence_start,
                        "end": lineno,
                        "lang": fence_lang,
                        "lines": fence_buf[:],
                    }
                )
                in_fence = False
            else:
                fence_buf.append(line)
            continue

        fence = FENCE_RE.match(line)
        if fence:
            in_fence = True
            fence_char = fence.group(1)[0]
            fence_len = len(fence.group(1))
            fence_start = lineno
            fence_lang = fence.group(2).strip()
            fence_buf = []
            continue

        visible = strip_comments_line(line, state, lineno, findings)
        visible_map[lineno] = visible
        all_scan_lines.append((lineno, visible, False))
        heading = HEADING_RE.match(visible)
        if heading:
            headings.append(
                {
                    "level": len(heading.group(1)),
                    "text": heading.group(2).strip(),
                    "line": lineno,
                }
            )

    if in_fence:
        fails.append(
            make_finding("UNCLOSED_CODE_FENCE", "code fence is never closed", fence_start)
        )
        code_blocks.append(
            {
                "start": fence_start,
                "end": len(lines),
                "lang": fence_lang,
                "lines": fence_buf[:],
            }
        )
    if state["in_comment"]:
        fails.append(
            make_finding(
                "UNCLOSED_HTML_COMMENT",
                "HTML comment is never closed",
                state["start_line"],
            )
        )
        close_comment(state, len(lines), findings)

    for block in code_blocks:
        for offset, text in enumerate(block["lines"]):
            all_scan_lines.append((block["start"] + 1 + offset, text, True))
    all_scan_lines.sort(key=lambda item: item[0])

    # Headings.
    h1s = [h for h in headings if h["level"] == 1]
    h2s = [h for h in headings if h["level"] == 2]
    if not h1s:
        fails.append(make_finding("MISSING_H1", "no level-1 heading (# Project name) found", 1))
    elif len(h1s) > 1:
        fails.append(
            make_finding(
                "MULTIPLE_H1",
                f"found {len(h1s)} level-1 headings; use exactly one",
                h1s[1]["line"],
            )
        )
    if len(h2s) < 2:
        fails.append(
            make_finding(
                "TOO_FEW_H2",
                f"found {len(h2s)} level-2 headings; a useful README needs at least two sections",
                None,
            )
        )
    if h2s and h2s[0]["line"] > FIRST_H2_LATE:
        warnings.append(
            make_finding(
                "LATE_FIRST_H2",
                f"first section starts at line {h2s[0]['line']}; keep the opening screen shorter",
                h2s[0]["line"],
            )
        )

    seen_h2 = {}
    for h in h2s:
        key = norm_heading(h["text"])
        if key in seen_h2:
            warnings.append(
                make_finding(
                    "DUPLICATE_H2",
                    f"duplicate section heading '{h['text']}' (first at line {seen_h2[key]})",
                    h["line"],
                )
            )
        else:
            seen_h2[key] = h["line"]

    # Tagline and first-screen checks.
    code_ranges = [(b["start"], b["end"]) for b in code_blocks]
    tagline = find_tagline(headings, visible_map, code_ranges, len(lines))
    if tagline is None:
        fails.append(
            make_finding(
                "NO_TAGLINE",
                "no prose value statement found under the H1; add one sentence saying "
                "what the project does and for whom",
                1,
            )
        )
    elif tagline["words"] > 35 or tagline["cjk"] > 60:
        warnings.append(
            make_finding(
                "TAGLINE_LONG",
                "opening value statement is long; aim for under 20 words",
                tagline["line"],
            )
        )

    # Code block placement and command detection.
    if code_blocks:
        first_start = min(b["start"] for b in code_blocks)
        if first_start > max(1, len(lines) // FIRST_CODE_RATIO):
            fails.append(
                make_finding(
                    "FIRST_CODE_BLOCK_LATE",
                    f"first code block starts at line {first_start}; put a usable "
                    f"command in the top third (before line {max(1, len(lines) // FIRST_CODE_RATIO)})",
                    first_start,
                )
            )

    has_command_block = False
    for block in code_blocks:
        content = "\n".join(block["lines"])
        if any(rx.search(content) for rx in COMMAND_RES):
            has_command_block = True
            break

    heading_blob = " ".join(h["text"] for h in headings)
    if not QUICKSTART_HEADING_RE.search(heading_blob) and not has_command_block:
        fails.append(
            make_finding(
                "NO_QUICKSTART",
                "no quick start/install/download section or install/run command found",
                None,
            )
        )

    docs_heading = bool(DOCS_HEADING_RE.search(heading_blob))
    docs_link = False

    # Links, images, badges, placeholders, local paths.
    badges = []
    image_count = 0
    link_count = 0
    relative_link_count = 0
    placeholder_fail_lines = set()
    local_path_warned = set()
    seen_links = set()

    def check_target(kind: str, text: str, target: str, lineno: int):
        nonlocal image_count, link_count, relative_link_count, docs_link
        target = relative_parts(target)
        if kind == "image":
            image_count += 1
        else:
            link_count += 1
        if kind == "image" and is_badge_url(target):
            badges.append((lineno, target, text))
        elif kind == "image" and not text.strip():
            warnings.append(
                make_finding(
                    "IMAGE_MISSING_ALT",
                    f"image has no alt text: {target[:80]}",
                    lineno,
                )
            )

        if not target:
            fails.append(make_finding("EMPTY_LINK", f"{kind} has an empty target", lineno))
            return
        if target == "#":
            warnings.append(
                make_finding("EMPTY_ANCHOR", f"{kind} target is just '#'", lineno)
            )
            return
        if target.startswith("#") or is_external(target):
            if kind == "link" and re.search(r"documentation|/docs\b|docs\.", target, re.I):
                docs_link = True
            return
        if target.startswith("~"):
            warnings.append(
                make_finding("LOCAL_HOME_LINK", f"link points at a home path: {target}", lineno)
            )
            return
        if re.match(r"^[A-Za-z]:[\\/]", target):
            warnings.append(
                make_finding("LOCAL_PATH_LINK", f"link points at a local path: {target}", lineno)
            )
            return
        if "{" in target or "}" in target:
            fails.append(
                make_finding("TEMPLATE_LINK", f"{kind} target still contains a template: {target}", lineno)
            )
            return
        relative_link_count += 1
        if re.search(r"(?:^|/)docs?/|documentation|(?:^|/)references?/|(?:^|/)guides?/", target, re.I):
            docs_link = True
        clean_path = unquote(re.split(r"[?#]", target, 1)[0])
        if not clean_path:
            return
        if clean_path.lower().endswith((".md", ".mdx", ".rst", ".txt")):
            name = Path(clean_path).name.lower()
            if name not in {"license", "license.md", "licence", "licence.md", "contributing.md"}:
                docs_link = True
        resolved = (base_dir / clean_path.lstrip("/")) if clean_path.startswith("/") else (base_dir / clean_path)
        key = (lineno, str(resolved))
        if key in seen_links:
            return
        seen_links.add(key)
        if not resolved.exists():
            fails.append(
                make_finding(
                    "BROKEN_LINK",
                    f"{kind} target does not exist: {target} (resolved to {resolved})",
                    lineno,
                )
            )
        elif kind == "image" and resolved.suffix.lower() not in IMAGE_SUFFIXES:
            fails.append(
                make_finding(
                    "IMAGE_TARGET_NOT_IMAGE",
                    f"image points at a local file that is not an image: {target}",
                    lineno,
                )
            )

    for lineno, visible in visible_map.items():
        text = INLINE_CODE_RE.sub(lambda m: " " * len(m.group(0)), visible)
        for match in extract_pairs_from_html(text):
            check_target(match[0], match[1], match[2], lineno)
        for kind, label, target in extract_inline_targets(text):
            check_target(kind, label, target, lineno)
        ref = REFDEF_RE.match(text)
        if ref:
            check_target("link", ref.group(1), ref.group(2), lineno)

    if len(badges) > max_badges:
        fail_line = badges[max_badges][0]
        fails.append(
            make_finding(
                "TOO_MANY_BADGES",
                f"found {len(badges)} badges; keep at most {max_badges} true ones",
                fail_line,
            )
        )

    # Placeholder scan across visible text and code blocks.
    for lineno, text, in_code in all_scan_lines:
        labels = []
        for rx, label in PLACEHOLDER_RES:
            if rx.search(text):
                labels.append(label)
        if not in_code:
            for rx, label in TEMPLATE_RES:
                if rx.search(text):
                    labels.append(label)
        if labels:
            placeholder_fail_lines.add(lineno)
            fails.append(
                make_finding(
                    "PLACEHOLDER",
                    f"visible placeholder-like text ({', '.join(labels)}); replace it with a "
                    "fact or an HTML comment '<!-- TODO(author): ... -->'",
                    lineno,
                )
            )
        local = LOCAL_PATH_RE.search(text)
        if local and lineno not in local_path_warned:
            local_path_warned.add(lineno)
            warnings.append(
                make_finding(
                    "LOCAL_PATH",
                    f"local absolute path in README: {local.group(1)[:100]}",
                    lineno,
                )
            )

    visible_blob = "\n".join(visible_map.values())
    if not docs_heading and not docs_link:
        warnings.append(
            make_finding(
                "NO_DOCS_NAVIGATION",
                "no documentation section or link to deeper docs found",
                None,
            )
        )
    if not LICENSE_RE.search(visible_blob) and "license" not in raw.lower():
        warnings.append(
            make_finding(
                "NO_LICENSE",
                "no license mention found; name the repository's license or flag it for the author",
                None,
            )
        )

    nonblank = sum(1 for line in lines if line.strip())
    if len(lines) > MAX_LINES_WARNING or nonblank > MAX_NONBLANK_WARNING:
        warnings.append(
            make_finding(
                "LONG_README",
                f"README is {len(lines)} lines ({nonblank} non-blank); consider routing "
                "detail to docs",
                None,
            )
        )

    # Deduplicate repeated link findings on the same line/code.
    def dedupe(items):
        out = []
        seen = set()
        for item in items:
            key = (item["code"], item["line"], item["message"])
            if key not in seen:
                seen.add(key)
                out.append(item)
        return out

    fails = dedupe(fails)
    warnings = dedupe(warnings)

    fails.sort(key=lambda x: (x["line"] is None, x["line"] or 0, x["code"]))
    warnings.sort(key=lambda x: (x["line"] is None, x["line"] or 0, x["code"]))

    stats = {
        "lines": len(lines),
        "nonblank_lines": nonblank,
        "headings": len(headings),
        "h1": len(h1s),
        "h2": len(h2s),
        "code_blocks": len(code_blocks),
        "first_code_block_line": min((b["start"] for b in code_blocks), default=None),
        "badges": len(badges),
        "images": image_count,
        "links": link_count,
        "relative_links": relative_link_count,
        "todo_markers": findings["todo_count"],
        "tagline_line": tagline["line"] if tagline else None,
    }
    return {
        "file": str(path),
        "pass": len(fails) == 0,
        "fails": fails,
        "warnings": warnings,
        "stats": stats,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Mechanically audit a README for the hot-readme skill."
    )
    parser.add_argument("readme", nargs="?", default="README.md", help="README file to audit")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    parser.add_argument(
        "--max-badges",
        type=int,
        default=MAX_BADGES,
        help=f"maximum badge images before failing (default: {MAX_BADGES})",
    )
    args = parser.parse_args(argv)

    path = Path(args.readme)
    if not path.is_file():
        message = f"audit_readme.py: file not found: {path}"
        if args.json:
            print(json.dumps({"pass": False, "error": message, "fails": [], "warnings": [], "stats": {}}, ensure_ascii=False))
        else:
            print(message, file=sys.stderr)
        return 2

    result = audit(path, args.max_badges)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        status = "PASS" if result["pass"] else "FAIL"
        print(
            f"{result['file']}: {status} "
            f"({len(result['fails'])} fail, {len(result['warnings'])} warning)"
        )
        for item in result["fails"]:
            loc = f"line {item['line']}: " if item["line"] is not None else ""
            print(f"  FAIL [{item['code']}] {loc}{item['message']}")
        for item in result["warnings"]:
            loc = f"line {item['line']}: " if item["line"] is not None else ""
            print(f"  WARN [{item['code']}] {loc}{item['message']}")
        s = result["stats"]
        print(
            "  stats: "
            f"{s['lines']} lines, {s['h2']} H2 sections, {s['code_blocks']} code blocks, "
            f"{s['badges']} badges, {s['images']} images, {s['todo_markers']} author TODOs"
        )
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
