"""Draws the open source card: pull requests to other people's repos, per week.

Usage: GITHUB_TOKEN=... python3 scripts/oss_card.py OUT_DIR
The token is optional. Switches from weeks to months once the weeks get too many.
"""
import datetime as dt
import json
import os
import sys
import urllib.request

USER = "mella7"
MAX_WEEKS = 16
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
THEMES = {
    "dark": dict(bg="#161b22", line="#30363d", text="#e6edf3", muted="#8b949e", rest="#3d444d", accent="#2dd4bf"),
    "light": dict(bg="#f6f8fa", line="#d0d7de", text="#1f2328", muted="#59636e", rest="#c4ccd4", accent="#0f766e"),
}


def fetch():
    """Return [(opened, merged, repo)] for every public PR outside the user's own repos."""
    prs, page = [], 1
    while True:
        url = ("https://api.github.com/search/issues?per_page=100&sort=created&order=asc"
               f"&q=type:pr+author:{USER}+-user:{USER}&page={page}")
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
        if os.environ.get("GITHUB_TOKEN"):
            req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
        data = json.load(urllib.request.urlopen(req, timeout=30))
        if data["incomplete_results"]:
            raise SystemExit("GitHub returned incomplete results, keeping the old card")
        for item in data["items"]:
            prs.append((dt.date.fromisoformat(item["created_at"][:10]),
                        bool(item["pull_request"]["merged_at"]), item["repository_url"]))
        if not data["items"] or len(prs) >= data["total_count"]:
            return prs
        page += 1


def buckets(prs, today):
    """Return (unit, [(label, opened, merged)]) from the first PR until today, gaps included."""
    first = min(day for day, _, _ in prs)
    monday = lambda d: d - dt.timedelta(days=d.weekday())
    unit, start = "week", monday
    step = lambda d: d + dt.timedelta(days=7)
    if (monday(today) - monday(first)).days // 7 + 1 > MAX_WEEKS:
        unit, start = "month", lambda d: d.replace(day=1)
        step = lambda d: (d + dt.timedelta(days=32)).replace(day=1)
    rows, cur = [], start(first)
    while cur <= today:
        hits = [merged for day, merged, _ in prs if start(day) == cur]
        label = f"{cur.day} {cur:%b}" if unit == "week" else f"{cur:%b}"
        rows.append((label, len(hits), sum(hits)))
        cur = step(cur)
    return unit, rows[-MAX_WEEKS:]


def draw(theme, prs, unit, rows):
    c = THEMES[theme]
    total, merged, repos = len(prs), sum(m for _, m, _ in prs), len({r for _, _, r in prs})
    out = []

    def text(x, y, s, size, fill, anchor="start", weight=400):
        out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c[fill]}" '
                   f'text-anchor="{anchor}" font-weight="{weight}">{s}</text>')

    for y, value, label, fill in ((80, merged, "merged", "accent"), (164, total, "opened", "text"),
                                  (248, repos, "projects", "text")):
        text(32, y, value, 44, fill, weight=500)
        text(32, y + 24, label, 18, "muted")
    out.append(f'<path d="M184 32V288" stroke="{c["line"]}"/>')

    left, right, top, base = 216, 868, 104, 248
    text(left, 52, f"Pull requests per {unit}", 20, "text", weight=500)
    for x, fill, label in ((648, "accent", "merged"), (748, "rest", "not merged")):
        out.append(f'<rect x="{x}" y="40" width="12" height="12" rx="3" fill="{c[fill]}"/>')
        text(x + 20, 52, label, 16, "muted")
    slot = (right - left) / len(rows)
    bar = min(56, slot * .6)
    scale = (base - top) / max(1, max(n for _, n, _ in rows))
    size = 16 if len(rows) <= 10 else 12
    for i, (label, n, m) in enumerate(rows):
        x, mid = left + slot * i + (slot - bar) / 2, left + slot * (i + .5)
        text(mid, 276, label, size, "muted", "middle")
        if not n:
            continue
        height, done = n * scale, m * scale
        out.append(f'<clipPath id="b{i}"><path d="M{x:.1f} {base}v-{height - 4:.1f}q0-4 4-4h{bar - 8:.1f}q4 0 4 4V{base}z"/></clipPath>'
                   f'<g clip-path="url(#b{i})"><rect x="{x:.1f}" y="{base - height:.1f}" width="{bar:.1f}" height="{height:.1f}" fill="{c["rest"]}"/>'
                   f'<rect x="{x:.1f}" y="{base - done:.1f}" width="{bar:.1f}" height="{done:.1f}" fill="{c["accent"]}"/></g>')
        text(mid, base - height - 8, n, 16, "text", "middle", 500)
    out.append(f'<path d="M{left} {base + .5}H{right}" stroke="{c["line"]}"/>')
    title = f"{total} pull requests to {repos} open source projects, {merged} merged"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="320" viewBox="0 0 900 320" role="img" '
            f'aria-label="{title}" font-family="{FONT}" style="font-variant-numeric:tabular-nums">'
            f'<rect x=".5" y=".5" width="899" height="319" rx="12" fill="{c["bg"]}" stroke="{c["line"]}"/>'
            + "".join(out) + "</svg>\n")


if __name__ == "__main__":
    prs = fetch()
    if not prs:
        raise SystemExit("no pull requests found, keeping the old card")
    unit, rows = buckets(prs, dt.datetime.now(dt.timezone.utc).date())
    for theme in THEMES:
        with open(os.path.join(sys.argv[1], f"oss-{theme}.svg"), "w") as f:
            f.write(draw(theme, prs, unit, rows))
    print(unit, rows)
