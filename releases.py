"""Refresh the release links in the profile from two public GitHub repositories."""
import json
import os
import re
from datetime import datetime
from pathlib import Path
from urllib.request import Request, urlopen

START = "<!-- releases:start -->"
END = "<!-- releases:end -->"
PROJECTS = {"sentinel": "Sentinel", "aramhex": "AramHex"}


def latest(repo):
    url = f"https://api.github.com/repos/saon3r/{repo}/releases/latest"
    request = Request(url, headers={"Accept": "application/vnd.github+json"})
    if token := os.getenv("GITHUB_TOKEN"):
        request.add_header("Authorization", f"Bearer {token}")
    with urlopen(request, timeout=15) as response:
        return json.load(response)


def update(markdown, fetch=latest):
    if markdown.count(START) != 1 or markdown.count(END) != 1 or markdown.index(START) > markdown.index(END):
        raise ValueError("Expected one pair of release markers")
    entries = []
    for repo, name in PROJECTS.items():
        release = fetch(repo)
        tag = release["tag_name"]
        if not re.fullmatch(r"v?[0-9]+(?:[.][0-9]+){1,3}", tag):
            raise ValueError(f"Unexpected version format in {repo}")
        date = datetime.fromisoformat(release["published_at"]).date()
        link = f"https://github.com/saon3r/{repo}/releases/tag/{tag}"
        entries.append((date, f"- `{date}`   [{name} {tag}]({link})"))
    block = "\n".join(line for _, line in sorted(entries, reverse=True))
    return markdown.split(START)[0] + START + "\n" + block + "\n" + END + markdown.split(END)[1]


if __name__ == "__main__":
    path = Path(__file__).with_name("README.md")
    original = path.read_text(encoding="utf-8-sig")
    revised = update(original)
    if original != revised:
        path.write_text(revised, encoding="utf-8", newline="\n")
        print("Updated the release links.")
    else:
        print("Release links are current.")
