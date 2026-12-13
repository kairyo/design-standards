#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 kairyo and contributors
"""Read-only structural checks; not a security or content certification."""

import hashlib
from html import unescape
import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
EXPECTED = (
    "README.md", "AGENTS.md", "CONTRIBUTING.md", "CHANGELOG.md",
    "LICENSE-NOTICE.md", "THIRD-PARTY-NOTICES.md", "REVIEW.md", "VERSION",
    "docs/01-principles.md", "docs/02-exploration.md",
    "docs/03-figma-handoff.md", "docs/04-design-systems.md",
    "docs/05-apple.md", "docs/06-android.md", "docs/07-inclusive-design.md",
    "docs/08-implementation-acceptance.md", "docs/09-reference-library.md",
    "docs/10-adoption-maintenance.md", "references/sources.md",
    "templates/design-brief.md", "templates/adoption-record.md",
    "templates/verification-record.md", "templates/tv-design-review.md",
    "templates/figma-editable-handoff.md",
    "examples/anonymous-cases.md",
    "examples/form-submit-recovery.md", "examples/stepped-form-branch-return.md",
    "examples/figma-variable-theme.md", "templates/landing-page-brief.md",
    "examples/adaptive-fidelity-regression.md",
    "examples/adaptive-navigation-materials.md",
    "templates/visual-direction-record.md",
    "skills/README.md", "skills/review-cases.md",
    "skills/design-direction-review/SKILL.md",
    "skills/design-direction-review/agents/openai.yaml",
    "skills/design-direction-review/references/visual-craft.md",
    "skills/adaptive-ui-review/SKILL.md",
    "skills/adaptive-ui-review/agents/openai.yaml",
    "skills/adaptive-ui-review/references/platform-sources.md",
    "README.en.md", "PROJECT_MANAGEMENT.md",
    ".github/ISSUE_TEMPLATE/documentation-change.md",
    ".github/ISSUE_TEMPLATE/validation-report.md",
    ".github/pull_request_template.md",
    "reviews/2026-11-03-github-management.md",
    "reviews/2026-11-05-figma-landing.md",
    "reviews/2026-11-06-form-validation.md",
    "reviews/2026-11-17-navigation-review.md",
    "reviews/2026-11-17-review-scope.md",
    "reviews/2026-12-02-apple-review.md",
    "reviews/2026-11-06-visual-craft.md",
    "reviews/2026-11-04-repository-review.md",
    "reviews/text-cases/README.md", "reviews/text-cases/inputs.json",
    "reviews/text-cases/rubric.json", "reviews/text-cases/2026-11-04-run.md",
    "tools/check_docs.py", "tools/test_check_docs.py",
    "LICENSE", "tools/LICENSE",
    "skills/design-direction-review/LICENSE",
    "skills/adaptive-ui-review/LICENSE",
)
LICENSE_SHA256 = {
    "LICENSE": "9e5f1b3c610b9c2da5c313bf81d577a7d1acec686bdb0384edefa6df0f90cd94",
    "skills/design-direction-review/LICENSE": "9e5f1b3c610b9c2da5c313bf81d577a7d1acec686bdb0384edefa6df0f90cd94",
    "skills/adaptive-ui-review/LICENSE": "9e5f1b3c610b9c2da5c313bf81d577a7d1acec686bdb0384edefa6df0f90cd94",
    "tools/LICENSE": "b8bd3684691b6a6d9a73328b7fa4bf492a354dbabd1b3cea219c3e3f7f2b65ab",
}
# Exact licensing and attribution URLs, separate from the design-source registry.
LICENSE_REFERENCE_URLS = {
    "https://creativecommons.org/licenses/by/4.0/",
    "https://github.com/kairyo/design-standards",
}
SKILL_NAMES = {"design-direction-review", "adaptive-ui-review"}
# Preserve the original six cases in order. Later cases can have their own criteria.
BASE_CASE_IDS = [f"T{i}" for i in range(1, 7)]
# The first run used the English rubric archived in PR #13.
ARCHIVED_RUBRIC_URL = (
    "https://github.com/kairyo/design-standards/blob/"
    "9dfe4618e58fc2d84f97b19f38f52d0928b96bff/reviews/text-cases/rubric.json"
)
CASE_GUIDANCE_FILES = {
    name for name in EXPECTED if name.startswith(("docs/", "templates/", "examples/"))
} | {
    "references/sources.md", "skills/design-direction-review/SKILL.md",
    "skills/adaptive-ui-review/SKILL.md",
    "skills/adaptive-ui-review/references/platform-sources.md",
}
ALLOWED_SOURCE_HOSTS = {
    "developer.apple.com", "developer.android.com", "help.figma.com",
    "www.w3.org", "www.designtokens.org", "github.com", "learn.chatgpt.com",
    "styledictionary.com", "react-aria.adobe.com",
}
ALLOWED_GITHUB_PATHS = {
    "/material-components/material-components-android",
    "/ant-design/ant-design/blob/46f0421cb8db963e35a41b822ceb9232d5c8ef57/docs/spec/research-form.zh-CN.md",
    "/dequelabs/axe-core/blob/6b52b841461bd23345970b91ec75fdaff6bad31a/README.md",
    "/elayadesign/ai-design-skills/blob/456d9e0d3e2d84c748bb143c6ca3d90c45e16213/skills/figma-designer/SKILL.md",
    "/elayadesign/ai-design-skills/blob/456d9e0d3e2d84c748bb143c6ca3d90c45e16213/skills/landing-page-design/SKILL.md",
    "/elayadesign/ai-design-skills/blob/456d9e0d3e2d84c748bb143c6ca3d90c45e16213/LICENSE",
    "/pbakaus/impeccable/blob/c3bb418ee38ee49a6b999b7752c1368f3123a2bd/.agents/skills/impeccable/reference/typeset.md",
    "/pbakaus/impeccable/blob/c3bb418ee38ee49a6b999b7752c1368f3123a2bd/.agents/skills/impeccable/reference/polish.md",
    "/pbakaus/impeccable/blob/c3bb418ee38ee49a6b999b7752c1368f3123a2bd/LICENSE",
    "/Dammyjay93/interface-design/blob/2f9be3206855bcb2d1d0af262c8bae25cba6658d/.claude/skills/interface-design/SKILL.md",
    "/Dammyjay93/interface-design/blob/2f9be3206855bcb2d1d0af262c8bae25cba6658d/LICENSE",
    "/cvs-health/ios-swiftui-accessibility-techniques/commit/1b9c129fc4df56a1caaf505b5736ae843c6aa3f4",
    "/cvs-health/ios-swiftui-accessibility-techniques/blob/1b9c129fc4df56a1caaf505b5736ae843c6aa3f4/LICENSE",
    "/dickwu/apple-design-skill/blob/ab027f02f51572fcf494cbc182dd26b888a1d2bd/SKILL.md",
    "/dickwu/apple-design-skill/blob/ab027f02f51572fcf494cbc182dd26b888a1d2bd/references/code-audit.md",
    "/dickwu/apple-design-skill/blob/ab027f02f51572fcf494cbc182dd26b888a1d2bd/README.md",
    "/dickwu/apple-design-skill/blob/ab027f02f51572fcf494cbc182dd26b888a1d2bd/LICENSE",
}
LINK = re.compile(r"(?<!!)\[[^\]\n]*\]\(([^)\n]+)\)")
CODE_SPAN = re.compile(r"(?<!`)(`+)(?!`)([^\n]*?)(?<!`)\1(?!`)")
REPOSITORY_GITHUB_PATH = re.compile(
    r"/kairyo/design-standards/(?:issues(?:/\d+)?|pulls|pull/\d+|milestones|milestone/\d+)"
)
URL = re.compile(r"https?://[^\s<>)\]，；。]+")
PRIVATE_PATH = re.compile(r"/(?:Users|home)/[^\s/]+/|(?:file|vscode)://")
SECRET = re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}")


def check_external_urls(name, content, errors):
    for url in URL.findall(content):
        parsed = urlsplit(url)
        if url in LICENSE_REFERENCE_URLS or url == ARCHIVED_RUBRIC_URL:
            continue
        # Repository tracking links are separate from external source references.
        if (parsed.scheme == "https" and parsed.netloc.lower() == "github.com"
                and REPOSITORY_GITHUB_PATH.fullmatch(parsed.path.rstrip("/"))):
            if parsed.query or parsed.username or parsed.password:
                errors.append(f"review URL parameters/identity in {name}")
            continue
        if parsed.hostname not in ALLOWED_SOURCE_HOSTS:
            errors.append(f"unregistered external host in {name}: {parsed.hostname}")
        if parsed.hostname == "github.com" and parsed.path.rstrip("/") not in ALLOWED_GITHUB_PATHS:
            errors.append(f"unregistered GitHub reference in {name}")
        if parsed.query or parsed.username or parsed.password:
            errors.append(f"review URL parameters/identity in {name}")


def unique_json_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def check_text_cases(text_contents, errors):
    """Check fixture correspondence only; never execute or grade responses."""
    archive = text_contents.get("reviews/text-cases/2026-11-04-run.md", "")
    links = [target for target in LINK.findall(archive) if target.endswith("rubric.json")]
    if links != [ARCHIVED_RUBRIC_URL, ARCHIVED_RUBRIC_URL]:
        errors.append("both first-run rubric links must point to the archived English file")

    fixtures = {}
    for name in ("inputs", "rubric"):
        path = f"reviews/text-cases/{name}.json"
        try:
            fixture = json.loads(text_contents.get(path, ""), object_pairs_hook=unique_json_object)
        except ValueError:
            errors.append(f"invalid case JSON: {path}")
            continue
        if (not isinstance(fixture, dict) or type(fixture.get("schema_version")) is not int
                or fixture["schema_version"] != 1):
            errors.append(f"invalid case schema: {path}")
            continue
        # Inspect decoded strings too: JSON escapes must not hide public URLs or paths.
        pending, strings = [fixture], []
        while pending:
            value = pending.pop()
            if isinstance(value, dict):
                pending.extend(value.keys())
                pending.extend(value.values())
            elif isinstance(value, list):
                pending.extend(value)
            elif isinstance(value, str):
                strings.append(value)
        decoded = "\n".join(strings)
        if PRIVATE_PATH.search(decoded) or SECRET.search(decoded):
            errors.append(f"potential private material: {path}")
        check_external_urls(path, decoded, errors)
        fixtures[name] = fixture
        cases = fixture.get("cases")
        if not isinstance(cases, list) or not cases:
            errors.append(f"missing case list: {path}")
            continue
        ids = []
        for case in cases:
            if not isinstance(case, dict) or not re.fullmatch(r"T[1-9]\d*", str(case.get("id", ""))):
                errors.append(f"invalid case ID: {path}")
                continue
            ids.append(case["id"])
            values = [case.get("prompt")] if name == "inputs" else case.get("required")
            if not isinstance(values, list) or not values or not all(
                    isinstance(value, str) and value.strip() for value in values):
                errors.append(f"missing case content: {path}: {case['id']}")
            elif name == "rubric" and case["id"] in BASE_CASE_IDS:
                if len(values) != 3 or len({v.strip() for v in values}) != 3:
                    errors.append(f"expected three distinct required judgments: {case['id']}")
        if len(ids) != len(set(ids)):
            errors.append(f"duplicate case IDs: {path}")
        fixture["checked_ids"] = ids
    if set(fixtures) != {"inputs", "rubric"}:
        return
    inputs, rubric = fixtures["inputs"], fixtures["rubric"]
    if inputs.get("checked_ids", [])[:len(BASE_CASE_IDS)] != BASE_CASE_IDS:
        errors.append("expected T1 through T6 in order before any additional cases")
    if inputs.get("checked_ids") != rubric.get("checked_ids"):
        errors.append("case inputs and rubric IDs/order differ")
    if not isinstance(inputs.get("instruction"), str) or not inputs["instruction"].strip():
        errors.append("missing shared case instruction")
    files = inputs.get("specification_files")
    if not isinstance(files, list) or not files or not all(
            isinstance(name, str) and name in text_contents and name in CASE_GUIDANCE_FILES
            for name in files):
        errors.append("invalid case specification file list")
    elif len(files) != len(set(files)):
        errors.append("duplicate case specification files")
    ratings = rubric.get("ratings")
    if not isinstance(ratings, dict) or set(ratings) != {"PASS", "PARTIAL", "FAIL", "NOT_RUN"} or not all(
            isinstance(value, str) and value.strip() for value in ratings.values()):
        errors.append("invalid case rating definitions")
    failures = rubric.get("failure_conditions")
    if not isinstance(failures, list) or len(failures) != 3 or not all(
            isinstance(value, str) and value.strip() for value in failures):
        errors.append("expected three nonempty case failure conditions")
    elif len({v.strip() for v in failures}) != 3:
        errors.append("duplicate case failure conditions")


def markdown_body(content, relative, errors):
    """Exclude fenced examples from both the heading index and local links."""
    lines = []
    closing = None
    for line in content.splitlines():
        if closing:
            if closing.fullmatch(line):
                closing = None
            continue
        # A backtick fence cannot have backticks in its info string.
        fence = re.match(r"^ {0,3}(`{3,}(?=[^`]*$)|~{3,})", line)
        if fence:
            marker = fence[1]
            closing = re.compile(r" {0,3}%s{%d,}[ \t]*" % (marker[0], len(marker)))
        else:
            lines.append(line)
    if closing:
        errors.append(f"unbalanced fenced code: {relative}")
    return "\n".join(lines)


def heading_text(title):
    """Protect code while removing markup that may span a literal identifier."""
    literals = []

    def reserve(span):
        literals.append(span[2])
        return f"\0{len(literals) - 1}\0"

    # NUL cannot occur in rendered Markdown. Keep placeholders inside outer emphasis.
    title = CODE_SPAN.sub(reserve, title.replace("\0", "\ufffd"))
    title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", title)
    title = re.sub(r"(?<!\w)(_{1,2})(.+?)\1(?!\w)", r"\2", title)
    return re.sub(r"\x00([0-9]+)\x00", lambda m: literals[int(m[1])], unescape(title))


def heading_anchors(body):
    """Index the repository's # through ###### headings in document order."""
    anchors = set()
    for match in re.finditer(r"^ {0,3}#{1,6}[ \t]+(.+)$", body, re.M):
        title = re.sub(r"[ \t]+#+[ \t]*$", "", match[1]).strip()
        base = "".join(
            ch for ch in heading_text(title).lower()
            if ch.isalnum() or ch in " _-" or unicodedata.category(ch).startswith("M")
        ).replace(" ", "-")
        anchor = base
        suffix = 0
        while anchor in anchors:
            suffix += 1
            anchor = f"{base}-{suffix}"
        anchors.add(anchor)
    return anchors


def check_local_links(documents, errors):
    anchors = {path: heading_anchors(body) for path, body in documents.items()}
    link_count = 0
    for path, body in documents.items():
        relative = path.relative_to(ROOT)
        # A code span can be a link label, but its contents are not links.
        for raw in LINK.findall(CODE_SPAN.sub("code", body)):
            target = raw.strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme:
                continue
            link_count += 1
            destination = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            if not destination.is_relative_to(ROOT) or not destination.is_file():
                errors.append(f"invalid local target in {relative}: {target}")
            elif parsed.fragment:
                fragment = unquote(parsed.fragment)
                if re.fullmatch(r"s\d{2}", fragment):
                    if f"## {fragment.upper()}" not in documents.get(destination, "").splitlines():
                        errors.append(f"missing source anchor in {relative}: {target}")
                elif destination in anchors and fragment not in anchors[destination]:
                    errors.append(f"missing section anchor in {relative}: {target}")
            if (len(relative.parts) >= 3 and relative.parts[0] == "skills"
                    and relative.parts[1] in SKILL_NAMES):
                skill_root = ROOT / "skills" / relative.parts[1]
                if not destination.is_relative_to(skill_root):
                    errors.append(f"skill-local link escapes package in {relative}: {target}")
    return link_count


def main():
    errors = []
    text_contents = {}
    for name in EXPECTED:
        path = ROOT / name
        if not path.is_file() or not path.stat().st_size:
            errors.append(f"missing or empty: {name}")
    actual_files = {
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob("*")
        if path.is_file() and ".git" not in path.relative_to(ROOT).parts
    }
    for name in sorted(actual_files - set(EXPECTED)):
        errors.append(f"unexpected file; review before publication: {name}")
    for name in EXPECTED:
        path = ROOT / name
        if not path.is_file():
            continue
        if path.is_symlink() or not path.resolve().is_relative_to(ROOT):
            errors.append(f"unexpected symlink or external target: {name}")
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"expected UTF-8 text: {name}")
            continue
        if PRIVATE_PATH.search(content) or SECRET.search(content):
            errors.append(f"potential private material: {name}")
        if (name in LICENSE_SHA256
                and hashlib.sha256(content.encode("utf-8")).hexdigest() != LICENSE_SHA256[name]):
            errors.append(f"license text differs from reviewed copy: {name}")
        text_contents[name] = content
    check_text_cases(text_contents, errors)
    documents = {
        ROOT / name: markdown_body(content, name, errors)
        for name, content in text_contents.items() if name.endswith(".md")
    }
    link_count = check_local_links(documents, errors)
    source_ids = set()
    for path, body in documents.items():
        relative = path.relative_to(ROOT)
        content = text_contents[relative.as_posix()]
        if not content.endswith("\n"):
            errors.append(f"missing final newline: {relative}")
        check_external_urls(relative, content, errors)
        if relative.as_posix() == "references/sources.md":
            matches = re.findall(r"^## (S\d{2})$", body, re.M)
            source_ids = set(matches)
            if len(matches) != len(source_ids):
                errors.append("duplicate source IDs")
    if source_ids != {f"S{i:02d}" for i in range(1, 41)}:
        errors.append("source registry must contain S01 through S40")
    if errors:
        print("FAIL\n" + "\n".join(errors))
        return 1
    print(f"PASS: {len(EXPECTED)} required files; {len(documents)} Markdown files; "
          f"{link_count} internal links; {len(source_ids)} source entries")
    print("Scope: structural checks only. Manual fact, privacy, license, and history review still required.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
