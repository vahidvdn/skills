#!/usr/bin/env python3
"""Dump a date range's raw activity: Claude Code sessions (your prompts) and git commits.

Usage: activity.py SINCE UNTIL   (dates YYYY-MM-DD, UNTIL exclusive)
"""
import glob, json, os, re, subprocess, sys
from collections import defaultdict

since, until = sys.argv[1], sys.argv[2]
NOISE = re.compile(r"^(<local-command|<command-message>|Caveat:|\[Request interrupted)")

sessions = defaultdict(lambda: {"cwd": "", "branch": "", "start": "", "prompts": []})
for path in glob.glob(os.path.expanduser("~/.claude/projects/*/*.jsonl")):
    if os.path.getmtime(path) < __import__("time").mktime(__import__("time").strptime(since, "%Y-%m-%d")):
        continue
    for line in open(path, errors="replace"):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        ts = d.get("timestamp", "")
        if d.get("type") != "user" or d.get("isMeta") or d.get("isSidechain") or not (since <= ts[:10] < until):
            continue
        c = d["message"]["content"]
        if isinstance(c, list):
            c = " ".join(p.get("text", "") for p in c if p.get("type") == "text")
        c = re.sub(r"<command-name>(.*?)</command-name>", r"\1", c)
        c = re.sub(r"<command-args>(.*?)</command-args>", r" \1", c, flags=re.S)
        c = re.sub(r"<[^>]+>[^<]*</[^>]+>", "", c).strip()
        if not c or NOISE.match(c):
            continue
        s = sessions[d["sessionId"]]
        s["cwd"] = s["cwd"] or d.get("cwd", "")
        s["branch"] = s["branch"] or d.get("gitBranch", "")
        s["start"] = s["start"] or ts[:16]
        s["prompts"].append(" ".join(c.split())[:240])

print("## Sessions (your prompts)")
repos = set()
for s in sorted(sessions.values(), key=lambda s: s["start"]):
    repos.add(s["cwd"])
    print(f"\n### {s['start']}  {s['cwd'].replace(os.path.expanduser('~'), '~')}  [{s['branch']}]")
    for p in s["prompts"][:12]:
        print(f"- {p}")

print("\n## Commits (author date, rebased duplicates folded)")
roots = set()
for cwd in repos:
    r = subprocess.run(["git", "-C", cwd, "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    if r.returncode == 0:
        roots.add(r.stdout.strip())
for root in sorted(roots):
    me = subprocess.run(["git", "-C", root, "config", "user.name"], capture_output=True, text=True).stdout.strip()
    out = subprocess.run(["git", "-C", root, "log", "--all", "--no-merges", f"--author={me}",
                          f"--since={since}", f"--until={until}", "--date=short", "--pretty=%ad %s"],
                         capture_output=True, text=True).stdout.splitlines()
    seen, rows = set(), []
    for row in out:
        d, subj = row.split(" ", 1)
        if since <= d < until and subj not in seen and not subj.startswith(("index on", "untracked files on", "WIP on")):
            seen.add(subj)
            rows.append(row)
    if rows:
        print(f"\n### {root.replace(os.path.expanduser('~'), '~')}")
        print("\n".join(sorted(rows)))
