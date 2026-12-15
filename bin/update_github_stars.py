#!/usr/bin/env python
"""Write the GitHub star count of every project's public repository to _data/stars.yml.
Repositories come from `github:` in _projects/*.md. A failed request keeps the previous count;
a repository that is private or missing is left out and its name is not printed."""

import glob
import json
import os
import re
import urllib.error
import urllib.request

import yaml

OUTPUT_FILE = "_data/stars.yml"

old = {}
if os.path.exists(OUTPUT_FILE):
    with open(OUTPUT_FILE) as f:
        old = (yaml.safe_load(f) or {}).get("repos") or {}

repos = set()
for path in glob.glob("_projects/*.md"):
    with open(path, encoding="utf-8") as f:
        front = yaml.safe_load(f.read().split("---", 2)[1]) or {}
    m = re.fullmatch(r"https://github\.com/([\w.-]+/[\w.-]+)", str(front.get("github") or ""))
    if m:
        repos.add(m.group(1))

headers = {"Accept": "application/vnd.github+json", "User-Agent": "site-ci"}
if os.environ.get("GH_TOKEN"):
    headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]

new = {}
for repo in sorted(repos):
    try:
        with urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/" + repo, headers=headers), timeout=20) as r:
            info = json.load(r)
        if not info["private"]:
            new[repo] = info["stargazers_count"]
            print("%s: %d stars" % (repo, new[repo]))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print("One repository is not public; skipped.")
        elif repo in old:
            new[repo] = old[repo]
            print("%s: HTTP %d, keeping %d" % (repo, e.code, old[repo]))
    except Exception as e:
        if repo in old:
            new[repo] = old[repo]
        print("Request failed (%s); keeping the previous count." % type(e).__name__)

if new != old:
    with open(OUTPUT_FILE, "w") as f:
        yaml.dump({"repos": new}, f, sort_keys=True)
    print("Star data saved to", OUTPUT_FILE)
