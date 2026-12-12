"""Refresh published release tags for featured repositories in README.md."""

from __future__ import annotations

import json
import os
import re
from collections.abc import Callable
from pathlib import Path
from urllib.request import Request, urlopen

START = "<!-- releases:start -->"
END = "<!-- releases:end -->"
OWNER = "saon3r"

PROJECTS: tuple[tuple[str, str, str], ...] = (
    (
        "sentinel",
        "Python · SARIF",
        "Local-first authentication anomaly detection & forensics (`k-NN MAD`, `EWMA`, `ensemble`, syslog/JSONL/CSV)",
    ),
    (
        "promptshield",
        "TypeScript · SARIF",
        "LLM prompt-injection, Unicode/Base64 deobfuscation, markdown exfiltration & secret egress scanner (`3.8 µs/prompt`)",
    ),
    (
        "traceval",
        "Python",
        "Deterministic LLM evaluation, safety assertions, and CI regression gating with PR diff reports",
    ),
    (
        "ratelimit-edge",
        "TypeScript · Lua",
        "High-throughput API abuse & brute-force mitigation (GCRA, Token Bucket, Sliding Window, atomic Redis Lua)",
    ),
)

_VERSION_RE = re.compile(r"^v?[0-9]+(?:\.[0-9]+){1,3}$")


def fetch_latest_tag(repo: str) -> str:
    url = f"https://api.github.com/repos/{OWNER}/{repo}/releases/latest"
    request = Request(url, headers={"Accept": "application/vnd.github+json"})
    if token := os.getenv("GITHUB_TOKEN"):
        request.add_header("Authorization", f"Bearer {token}")
    with urlopen(request, timeout=15) as response:
        payload = json.load(response)
    return str(payload["tag_name"])


def update(markdown: str, fetch: Callable[[str], str] = fetch_latest_tag) -> str:
    if (
        markdown.count(START) != 1
        or markdown.count(END) != 1
        or markdown.index(START) > markdown.index(END)
    ):
        raise ValueError("Expected one pair of release markers")

    rows = [
        "| Project | Stack | Focus | Release |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for repo, stack, summary in PROJECTS:
        tag = fetch(repo)
        if not _VERSION_RE.fullmatch(tag):
            raise ValueError(f"Unexpected version format for {repo}: {tag!r}")
        repo_url = f"https://github.com/{OWNER}/{repo}"
        rows.append(
            f"| **[{repo}]({repo_url})** | `{stack}` | {summary} | "
            f"[`{tag}`]({repo_url}/releases/tag/{tag}) |"
        )

    block = "\n".join(rows)
    return markdown.split(START)[0] + START + "\n" + block + "\n" + END + markdown.split(END)[1]


if __name__ == "__main__":
    path = Path(__file__).with_name("README.md")
    original = path.read_text(encoding="utf-8-sig")
    revised = update(original)
    if original != revised:
        path.write_text(revised, encoding="utf-8", newline="\n")
        print("Updated release table.")
    else:
        print("Release table is current.")
