"""GitHub data with a persistent last-good cache.

Every metric is fetched independently. A failed request never blanks a value: the
previous good value in data/cache.json is kept, and the cache file only changes
when a fresh value differs. Nothing here stores timestamps, so unchanged data
means unchanged files and no commit.
"""
import json
import os
import urllib.parse
import urllib.request
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / "cache.json"
API = os.environ.get("GITHUB_API_URL", "https://api.github.com").rstrip("/")
GRAPHQL = os.environ.get("GITHUB_GRAPHQL_URL", f"{API}/graphql")
TOKEN = os.environ.get("GITHUB_TOKEN")

Q_CALENDAR = ("query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{"
              "weeks{contributionDays{contributionCount date}}}}}}")


def _request(url, data=None):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "nomadx3dg-profile"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def fetch(name, url, data=None):
    """Returns parsed JSON, or None (logged) on any failure."""
    try:
        body = _request(url, data)
    except Exception as e:  # network, HTTP, rate limit, bad JSON: all non-fatal
        print(f"[{name}] unavailable: {type(e).__name__}: {e}")
        return None
    print(f"[{name}] ok")
    return body


def search(name, endpoint, query, per_page=1, page=1):
    q = urllib.parse.quote(query, safe=":+")
    return fetch(name, f"{API}/search/{endpoint}?q={q}&per_page={per_page}&page={page}")


def load_cache():
    try:
        return json.loads(CACHE.read_text())
    except Exception:
        return {}


def save_cache(cache):
    text = json.dumps(cache, indent=1, sort_keys=True) + "\n"
    if not CACHE.exists() or CACHE.read_text() != text:
        CACHE.parent.mkdir(exist_ok=True)
        CACHE.write_text(text)
        print("[cache] updated")


def refresh(user):
    """Fetch what is reachable, merge into the cache, and return the merged snapshot."""
    cache = load_cache()
    stats = dict(cache.get("stats", {}))
    repos = dict(cache.get("repos", {}))

    found, page, total = [], 1, None
    while True:
        r = search("repos", "repositories", f"user:{user} fork:false", 100, page)
        if not r or "items" not in r:
            print("[repos] no usable data, keeping cached repositories")
            found = None
            break
        total = r["total_count"]
        found += r["items"]
        if len(found) >= total or page >= 3:
            break
        page += 1
    if found is not None:
        stats["repos"] = total
        stats["stars"] = sum(i["stargazers_count"] for i in found)
        repos = {i["name"]: {"language": i["language"], "stars": i["stargazers_count"],
                             "forks": i["forks_count"], "pushed": (i["pushed_at"] or "")[:10]}
                 for i in found}

    for key, endpoint, q in (("prs", "issues", f"author:{user} type:pr"),
                             ("issues", "issues", f"author:{user} type:issue"),
                             ("commits", "commits", f"author:{user}")):
        r = search(key, endpoint, q)
        if r and isinstance(r.get("total_count"), int):
            stats[key] = r["total_count"]
        else:
            print(f"[{key}] no usable data, keeping cached value")

    calendar = dict(cache.get("calendar", {}))
    if TOKEN:
        body = fetch("calendar", GRAPHQL, json.dumps({"query": Q_CALENDAR, "variables": {"u": user}}).encode())
        try:
            weeks = body["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
            days = {d["date"]: d["contributionCount"] for w in weeks for d in w["contributionDays"]}
            if days:
                calendar = dict(sorted(days.items()))
        except (TypeError, KeyError):
            print("[calendar] unexpected response, keeping cached calendar")
    else:
        print("[calendar] skipped: no GITHUB_TOKEN, keeping cached calendar")

    snap = {"stats": stats, "repos": repos, "calendar": calendar}
    save_cache(snap)
    return snap


def streaks(calendar):
    """(current, longest) consecutive-day contribution streaks from a date->count map."""
    if not calendar:
        return 0, 0
    days = sorted(calendar)
    best = run = 0
    prev = None
    for d in days:
        cur = date.fromisoformat(d)
        if not calendar[d]:
            run = 0
        elif prev is not None and cur - prev == timedelta(1) and run:
            run += 1
        else:
            run = 1
        best = max(best, run)
        prev = cur
    current, i = 0, len(days) - 1
    if i >= 0 and not calendar[days[i]]:  # today may not have happened yet
        i -= 1
    while i >= 0 and calendar[days[i]]:
        current += 1
        i -= 1
    return current, best
