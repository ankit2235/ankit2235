"""Rewrite the PR tables in README.md with live data from GitHub."""

import json
import os
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_FILE = ROOT / "prs.json"
README_FILE = ROOT / "README.md"
START = "<!-- PRS:START -->"
END = "<!-- PRS:END -->"

QUERY = """
query($q: String!, $cursor: String) {
  search(query: $q, type: ISSUE, first: 100, after: $cursor) {
    pageInfo { hasNextPage endCursor }
    nodes {
      ... on PullRequest {
        number
        title
        url
        state
        isDraft
        reviewDecision
        repository { nameWithOwner }
        comments(last: 10) { nodes { body } }
      }
    }
  }
}
"""


def graphql(variables: dict, token: str) -> dict:
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": variables}).encode(),
        headers={"Authorization": f"Bearer {token}", "User-Agent": "profile-pr-list"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        body = json.load(response)
    if "errors" in body:
        raise RuntimeError(body["errors"])
    return body["data"]


def fetch_prs(author: str, repos: list[str], token: str) -> list[dict]:
    query = f"is:pr author:{author} " + " ".join(f"repo:{repo}" for repo in repos)
    prs: list[dict] = []
    cursor = None
    while True:
        result = graphql({"q": query, "cursor": cursor}, token)["search"]
        prs.extend(node for node in result["nodes"] if node)
        if not result["pageInfo"]["hasNextPage"]:
            return prs
        cursor = result["pageInfo"]["endCursor"]


def clean_title(title: str) -> str:
    """Turn 'Python: fix(scope): do x' into 'Do x'."""
    title = re.sub(r"^Python:\s*", "", title)
    title = re.sub(r"^\w+(\([^)]*\))?!?:\s*", "", title)
    return title[:1].upper() + title[1:]


def status(pr: dict, closed_reason: str | None) -> str:
    if pr["state"] == "MERGED":
        return "✅ Merged"
    if pr["state"] == "CLOSED":
        bodies = (comment["body"] for comment in pr["comments"]["nodes"])
        if any("merged via Copybara" in body for body in bodies):
            return "✅ Merged (via Copybara)"
        return f"⚪ Closed: {closed_reason}" if closed_reason else "⚪ Closed without merging"
    if pr["isDraft"]:
        return "📝 Open: draft"
    if pr["reviewDecision"] == "CHANGES_REQUESTED":
        return "🟡 Open: maintainers asked for changes"
    if pr["reviewDecision"] == "APPROVED":
        return "🟢 Open: approved, waiting to be merged"
    return "🟡 Open: waiting for review"


def render(config: dict, prs: list[dict]) -> str:
    overrides: dict = config.get("overrides", {})
    statuses = [
        status(pr, overrides.get(f"{pr['repository']['nameWithOwner']}#{pr['number']}", {}).get("closed_reason"))
        for pr in prs
    ]
    merged = sum(s.startswith("✅") for s in statuses)
    still_open = sum("Open:" in s for s in statuses)
    closed = len(statuses) - merged - still_open
    lines = [
        "### Open source contributions",
        "",
        f"**{len(prs)} pull requests:** {merged} merged · {still_open} open · {closed} closed without merging",
        "",
    ]
    for repo in config["repos"]:
        name = repo["name"]
        label = f" ({repo['label']})" if "label" in repo else ""
        lines += [f"#### [{name}](https://github.com/{name}){label}", ""]
        if "note" in repo:
            lines += [f"> {repo['note']}", ""]
        lines += ["| PR | Description | Status |", "|----|-------------|--------|"]
        repo_prs = [pr for pr in prs if pr["repository"]["nameWithOwner"] == name]
        for pr in sorted(repo_prs, key=lambda pr: pr["number"]):
            override = overrides.get(f"{name}#{pr['number']}", {})
            description = override.get("description") or clean_title(pr["title"])
            description = description.replace("|", "\\|")
            pr_status = status(pr, override.get("closed_reason"))
            lines.append(f"| [#{pr['number']}]({pr['url']}) | {description} | {pr_status} |")
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    config = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
    repos = [repo["name"] for repo in config["repos"]]
    prs = fetch_prs(config["author"], repos, os.environ["GITHUB_TOKEN"])

    readme = README_FILE.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + ".*?" + re.escape(END), re.DOTALL)
    if not pattern.search(readme):
        raise SystemExit(f"README.md must contain {START} and {END}")
    table = f"{START}\n{render(config, prs)}\n{END}"
    README_FILE.write_text(pattern.sub(lambda _: table, readme), encoding="utf-8")


if __name__ == "__main__":
    main()
