"""Summarize the public Catecash Roadmap in the organization profile."""

import html
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


API = "https://api.github.com/orgs/catecash/projectsV2/1"
PROFILE = Path(__file__).resolve().parents[1] / "profile" / "README.md"
START = "<!-- ROADMAP:START -->"
END = "<!-- ROADMAP:END -->"


def fetch(url):
    request = Request(url, headers={
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2026-03-10",
        "User-Agent": "catecash-public-roadmap",
    })
    with urlopen(request, timeout=20) as response:
        return json.load(response), response.headers.get("Link", "")


def list_public_items():
    if fetch(API)[0]["public"] is not True:
        raise RuntimeError("The Catecash roadmap must be public to refresh the profile.")

    # GitHub returns only the title unless the field IDs are requested.
    url = API + "/items?per_page=100&fields=450596692,450596694"
    visited = set()
    while url:
        parsed = urlsplit(url)
        if url in visited or (parsed.scheme, parsed.netloc, parsed.path) != (
            "https", "api.github.com", urlsplit(API).path + "/items"
        ):
            raise RuntimeError("Unexpected roadmap pagination link.")
        visited.add(url)
        items, links = fetch(url)
        for item in items:
            if item["archived_at"] or item["content_type"] not in {"DraftIssue", "Issue", "PullRequest"}:
                continue
            fields = {field["name"]: field["value"] for field in item["fields"]}
            title = fields.get("Title", {}).get("raw")
            if title:
                status = (fields.get("Status") or {}).get("name", {}).get("raw") or "Unassigned"
                yield title, status
        next_page = re.search(r'<([^>]+)>;\s*rel="next"', links)
        url = next_page[1] if next_page else None


def markdown_cell(text):
    text = html.escape(" ".join(text.split()))
    return re.sub(r"([\\|`*_~\[\]@])", lambda match: f"&#{ord(match[1])};", text)


def main():
    before = PROFILE.read_text(encoding="utf-8")
    if before.count(START) != 1 or before.count(END) != 1:
        raise RuntimeError("Expected one pair of roadmap markers.")
    intro, summary = before.split(START, 1)
    _, rest = summary.split(END, 1)
    rows = [f"| {markdown_cell(title)} | {markdown_cell(status)} |" for title, status in list_public_items()]
    lines = ["| Roadmap item | Status |", "| --- | --- |", *rows] if rows else ["The board has no active items."]
    after = intro + START + "\n\n" + "\n".join(lines) + "\n\n" + END + rest
    if after != before:
        PROFILE.write_text(after, encoding="utf-8")
    print(f"Read {len(rows)} public roadmap items.")


if __name__ == "__main__":
    main()
