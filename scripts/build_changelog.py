#!/usr/bin/env python3
"""Build a release changelog from conventional commits.

Usage:
    python3 scripts/build_changelog.py --range v0.1.0..v0.2.0 --version v0.2.0

The changelog is written in English, grouped by commit type,
with one line per commit and a link to the commit on GitHub. It never
invents entries: only commits in the given range appear.
"""

import argparse
import re
import subprocess
import sys

REPO_URL = "https://github.com/gab3mioni/gab3-skills"

CONVENTIONAL_RE = re.compile(
    r"^(?P<type>[a-z]+)(?:\((?P<scope>[^)]+)\))?(?P<breaking>!)?: (?P<description>.+)$"
)

SECTIONS = [
    ("breaking", "Breaking Changes"),
    ("feat", "Features"),
    ("fix", "Fixes"),
    ("docs", "Docs"),
    ("other", "Others"),
]

TYPE_TO_SECTION = {
    "feat": "feat",
    "fix": "fix",
    "docs": "docs",
    "style": "other",
    "refactor": "other",
    "perf": "other",
    "test": "other",
    "build": "other",
    "ci": "other",
    "chore": "other",
    "revert": "other",
}


def parse_commit(sha, message):
    """Return (section_key, description, scope) for one commit."""
    lines = message.strip().splitlines()
    subject = lines[0].strip() if lines else ""
    body = "\n".join(lines[1:])
    match = CONVENTIONAL_RE.match(subject)
    breaking = bool(match and match.group("breaking"))
    breaking = breaking or "BREAKING CHANGE:" in body or "BREAKING-CHANGE:" in body
    if breaking:
        section = "breaking"
    elif match:
        section = TYPE_TO_SECTION.get(match.group("type"), "other")
    else:
        section = "other"
    if match:
        description = match.group("description").strip()
        scope = match.group("scope")
    else:
        description = subject
        scope = None
    return section, description, scope


def group_commits(commits):
    """Group parsed commits into ordered sections.

    commits: iterable of (sha, message). Returns a list of
    (section_title, [(description, scope, sha), ...]) in section order,
    omitting empty sections.
    """
    grouped = {key: [] for key, _ in SECTIONS}
    for sha, message in commits:
        section, description, scope = parse_commit(sha, message)
        grouped[section].append((description, scope, sha))
    titles = dict(SECTIONS)
    return [(titles[key], entries) for key, entries in grouped.items() if entries]


def render_changelog(version, grouped, repo_url=REPO_URL):
    """Render the grouped commits as Markdown."""
    out = [f"## {version}", ""]
    for title, entries in grouped:
        out.append(f"### {title}")
        out.append("")
        for description, scope, sha in entries:
            scope_text = f" ({scope})" if scope else ""
            out.append(
                f"- {description}{scope_text} "
                f"([{sha[:7]}]({repo_url}/commit/{sha}))"
            )
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def read_commits(git_range):
    """Read (sha, message) pairs from git log for the given range."""
    result = subprocess.run(
        ["git", "log", git_range, "--pretty=format:%H%x1f%B%x1e"],
        capture_output=True,
        text=True,
        check=True,
    )
    commits = []
    for record in result.stdout.split("\x1e"):
        record = record.strip("\n")
        if not record.strip():
            continue
        sha, _, message = record.partition("\x1f")
        commits.append((sha.strip(), message))
    return commits


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Build a release changelog from conventional commits."
    )
    parser.add_argument("--range", required=True, help="git log range, e.g. v0.1.0..v0.2.0")
    parser.add_argument("--version", required=True, help="release version, e.g. v0.2.0")
    parser.add_argument("--repo-url", default=REPO_URL)
    args = parser.parse_args(argv)
    commits = read_commits(args.range)
    grouped = group_commits(commits)
    sys.stdout.write(render_changelog(args.version, grouped, args.repo_url))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
