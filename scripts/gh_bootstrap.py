#!/usr/bin/env python3
"""Create labels, milestones, epics and issues on a GitHub repo from a plan file.

Safe to run more than once: existing labels, milestones and issues (matched by title)
are reused, not duplicated.

Examples
  python3 scripts/gh_bootstrap.py --repo me/ionosphere-blindspot-prep --plan plan/prep_issues.json
  python3 scripts/gh_bootstrap.py --repo me/ionosphere-blindspot-prep --plan plan/prep_issues.json --dry-run
  python3 scripts/gh_bootstrap.py --repo me/ionosphere-blindspot-prep --plan plan/prep_issues.json --assign-only
  python3 scripts/gh_bootstrap.py ... --project "Ionosphere Blindspot — Prep"   (needs: gh auth refresh -s project)

Requires the GitHub CLI (gh), logged in.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TASKS_START = "<!-- TASKS:START -->"
TASKS_END = "<!-- TASKS:END -->"


def gh(args, input_obj=None, check=True):
    """Run gh and return parsed JSON (or text)."""
    proc = subprocess.run(
        ["gh", *args],
        input=json.dumps(input_obj) if input_obj is not None else None,
        capture_output=True,
        text=True,
    )
    if check and proc.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args)}\n{proc.stderr.strip()}")
    out = proc.stdout.strip()
    if not out:
        return None
    try:
        return json.loads(out)
    except json.JSONDecodeError:
        return out


def api(method, path, body=None, check=True):
    args = ["api", "-X", method, path, "-H", "Accept: application/vnd.github+json"]
    if body is not None:
        args += ["--input", "-"]
    return gh(args, body, check=check)


def paginate(path):
    items = gh(["api", "--paginate", "--slurp", path])
    return [x for page in (items or []) for x in page]


def owners_of(labels):
    return [l.split(":", 1)[1] for l in labels if l.startswith("owner:") and l != "owner:all"]


def assignees_for(labels, team):
    names = owners_of(labels)
    if "owner:all" in labels:
        names = list(team)
    return sorted({team[n]["github"] for n in names if n in team and team[n].get("github")})


def owner_line(labels, team):
    names = owners_of(labels)
    if "owner:all" in labels:
        return "Whole team"
    return ", ".join(team.get(n, {}).get("name", n) for n in names) or "unassigned"


def tasks_block(children, numbers, states):
    lines = [TASKS_START, "### Tasks"]
    for issue in children:
        n = numbers.get(issue["title"])
        if n is None:
            lines.append(f"- [ ] {issue['title']}")
        else:
            tick = "x" if states.get(n) == "closed" else " "
            lines.append(f"- [{tick}] #{n}")
    lines.append(TASKS_END)
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--repo", required=True, help="owner/name")
    p.add_argument("--plan", required=True)
    p.add_argument("--labels", default=str(ROOT / "plan/labels.json"))
    p.add_argument("--team", default=str(ROOT / "plan/team.json"))
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--assign-only", action="store_true", help="invite teammates and (re)assign existing issues")
    p.add_argument("--project", help="also create a GitHub Project board with this title")
    a = p.parse_args()

    plan = json.loads(Path(a.plan).read_text())
    labels = json.loads(Path(a.labels).read_text())
    team = json.loads(Path(a.team).read_text())["members"]
    repo = a.repo

    if a.dry_run:
        print(f"[dry-run] {repo}: {len(labels)} labels, {len(plan['milestones'])} milestones, "
              f"{len(plan['epics'])} epics, {len(plan['issues'])} issues")
        for m in plan["milestones"]:
            print(f"\n== {m['title']}  (due {m['due_on']})")
            for e in plan["epics"]:
                if e["milestone"] == m["key"]:
                    print(f"   [EPIC] {e['title']}")
            for i in plan["issues"]:
                if i["milestone"] == m["key"]:
                    print(f"   - {i['title']}  [{owner_line(i['labels'], team)}]")
        missing = [k for k, v in team.items() if not v.get("github")]
        if missing:
            print(f"\nNote: no GitHub username yet for {', '.join(missing)} -> owner labels only.")
        return

    me = gh(["api", "user", "-q", ".login"])

    # Collaborators
    for key, m in team.items():
        u = m.get("github")
        if u and u.lower() != str(me).lower():
            api("PUT", f"repos/{repo}/collaborators/{u}", {"permission": "push"}, check=False)
            print(f"invite requested: {u}")

    existing = {i["title"]: i for i in paginate(f"repos/{repo}/issues?state=all&per_page=100")
                if "pull_request" not in i}

    if a.assign_only:
        for item in plan["epics"] + plan["issues"]:
            iss = existing.get(item["title"])
            people = assignees_for(item["labels"], team)
            if iss and people:
                api("POST", f"repos/{repo}/issues/{iss['number']}/assignees", {"assignees": people}, check=False)
                print(f"#{iss['number']} -> {', '.join(people)}")
        return

    # Labels
    for l in labels:
        gh(["label", "create", l["name"], "--repo", repo, "--color", l["color"],
            "--description", l["description"], "--force"])
    print(f"labels: {len(labels)}")

    # Milestones
    ms = {m["title"]: m["number"] for m in paginate(f"repos/{repo}/milestones?state=all&per_page=100")}
    mnum = {}
    for m in plan["milestones"]:
        if m["title"] not in ms:
            r = api("POST", f"repos/{repo}/milestones",
                    {"title": m["title"], "description": m["description"], "due_on": m["due_on"]})
            ms[m["title"]] = r["number"]
        mnum[m["key"]] = ms[m["title"]]
    print(f"milestones: {len(mnum)}")

    def create(item, body):
        if item["title"] in existing:
            return existing[item["title"]]
        payload = {"title": item["title"], "body": body, "labels": item["labels"],
                   "milestone": mnum[item["milestone"]]}
        # Assign separately: GitHub rejects the whole issue (HTTP 422) if any
        # assignee has not accepted the collaborator invite yet.
        r = api("POST", f"repos/{repo}/issues", payload)
        people = assignees_for(item["labels"], team)
        if people:
            api("POST", f"repos/{repo}/issues/{r['number']}/assignees",
                {"assignees": people}, check=False)
        existing[item["title"]] = r
        print(f"  #{r['number']} {item['title']}")
        return r

    # Epics first, so tasks can point at them
    epics = {}
    for e in plan["epics"]:
        body = (f"{e['body']}\n\n**Owner:** {owner_line(e['labels'], team)}\n\n"
                f"{TASKS_START}\n_Task list is filled in by the bootstrap._\n{TASKS_END}")
        epics[e["key"]] = create(dict(e, labels=e["labels"] + ["epic"]), body)

    # Tasks
    for i in plan["issues"]:
        ep = epics[i["epic"]]
        body = (f"{i['body']}\n\n---\n**Owner:** {owner_line(i['labels'], team)} · "
                f"**Epic:** #{ep['number']}")
        create(i, body)

    # Epic task lists + native sub-issues (progress bar on the epic)
    numbers = {t: v["number"] for t, v in existing.items()}
    states = {v["number"]: v.get("state", "open") for v in existing.values()}
    for e in plan["epics"]:
        ep = epics[e["key"]]
        children = [i for i in plan["issues"] if i["epic"] == e["key"]]
        body = (f"{e['body']}\n\n**Owner:** {owner_line(e['labels'], team)}\n\n"
                f"{tasks_block(children, numbers, states)}")
        api("PATCH", f"repos/{repo}/issues/{ep['number']}", {"body": body})
        for c in children:
            child = existing[c["title"]]
            api("POST", f"repos/{repo}/issues/{ep['number']}/sub_issues",
                {"sub_issue_id": child["id"]}, check=False)
    print(f"epics linked: {len(epics)}")

    if a.project:
        try:
            owner = repo.split("/")[0]
            proj = gh(["project", "create", "--owner", owner, "--title", a.project, "--format", "json"])
            num = str(proj["number"])
            gh(["project", "link", num, "--owner", owner, "--repo", repo], check=False)
            for v in existing.values():
                gh(["project", "item-add", num, "--owner", owner, "--url", v["html_url"]], check=False)
            print(f"project board: {proj.get('url')}")
        except RuntimeError as err:
            print("Project board skipped. Run `gh auth refresh -s project` and retry with --project.\n", err)

    print(f"\nDone: https://github.com/{repo}/issues")


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as err:
        sys.exit(f"Error: {err}")
