"""Generate the profile's aggregate charts with GitHub CLI and the standard library."""
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from html import escape
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

USER = "amangit1314"
TODAY = datetime.now(timezone.utc).date()


def query(selection):
    document = 'query { user(login: "' + USER + '") {' + selection + '} }'
    result = subprocess.check_output(["gh", "api", "graphql", "-f", "query=" + document])
    return json.loads(result)["data"]["user"]


def languages():
    sizes = Counter()
    repos = 0
    cursor = "null"
    while True:
        user = query("""
          createdAt
          repositories(first: 100, after: CURSOR, privacy: PUBLIC,
                       ownerAffiliations: OWNER, isFork: false) {
            pageInfo { hasNextPage endCursor }
            nodes { name languages(first: 100) { totalSize edges { size node { name } } } }
          }
        """.replace("CURSOR", cursor))
        page = user["repositories"]
        for repo in page["nodes"]:
            if repo["name"] == USER:
                continue
            repos += 1
            data = repo["languages"]
            if sum(edge["size"] for edge in data["edges"]) != data["totalSize"]:
                raise ValueError("Incomplete language data")
            for edge in data["edges"]:
                sizes[edge["node"]["name"]] += edge["size"]
        if not page["pageInfo"]["hasNextPage"]:
            return date.fromisoformat(user["createdAt"][:10]), sizes, repos
        cursor = json.dumps(page["pageInfo"]["endCursor"])


def calendar(start):
    counts = {}
    for year in range(start.year, TODAY.year + 1):
        first = max(start, date(year, 1, 1))
        last = min(TODAY, date(year, 12, 31))
        selection = f'contributionsCollection(from:"{first}T00:00:00Z",to:"{last}T23:59:59Z")'
        user = query(selection + ' { contributionCalendar { weeks { contributionDays { date contributionCount } } } }')
        for week in user["contributionsCollection"]["contributionCalendar"]["weeks"]:
            for day in week["contributionDays"]:
                stamp = date.fromisoformat(day["date"])
                if first <= stamp <= last:
                    counts[stamp] = day["contributionCount"]
    if len(counts) != (TODAY - start).days + 1:
        raise ValueError("Incomplete contribution history")
    return sorted(counts.items())


class Chart:
    def __init__(self, title, height):
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 864 {height}" width="864" height="{height}" role="img">',
            f'<title>{escape(title)}</title>',
            f'<rect width="864" height="{height}" rx="16" fill="#101923"/>',
            '<g font-family="Segoe UI,Arial,sans-serif">',
        ]
        self.text(32, 34, title, 16, "#62e1bc")

    def text(self, x, y, content, size=15, color="#c6d6e4", end=False):
        anchor = "end" if end else "start"
        self.parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{escape(str(content))}</text>')

    def rect(self, x, y, width, height, color, tip=""):
        self.parts.append(f'<rect x="{x:.2f}" y="{y}" width="{width:.2f}" height="{height}" rx="3" fill="{color}"><title>{escape(tip)}</title></rect>')

    def save(self, name):
        svg = "\n".join(self.parts + ["</g></svg>", ""])
        ET.fromstring(svg)
        Path(f"assets/{name}.svg").write_text(svg)


def activity(days, name, title, interval):
    chart = Chart(title, 294)
    chart.text(832, 34, days[0][0].strftime("%d %b %Y") + " – " + days[-1][0].strftime("%d %b %Y"), end=True)
    buckets = Counter()
    streak = best = active = 0
    for i, (stamp, count) in enumerate(days):
        key = stamp.strftime("%Y-%m") if interval == "Month" else i // (7 if interval == "Week" else 5)
        buckets[key] += count
        active += count > 0
        streak = streak + 1 if count else 0
        best = max(streak, best)
    stats = [(sum(buckets.values()), "Contributions"), (active, "Active days"), (best, "Longest streak · days")]
    for i, (value, label) in enumerate(stats):
        chart.text(32+270*i, 81, f"{value:,}", 34, "#ffffff")
        chart.text(32+270*i, 105, label, 17)
    peak = max(buckets.values())
    step = 800 / len(buckets)
    for i, (key, count) in enumerate(buckets.items()):
        h = max(3, round(105 * count / max(1, peak)))
        chart.rect(32+i*step, 235-h, step*.78, h, "#64dfbe" if count else "#344757", f"{interval} {key if interval=='Month' else i+1} · {count}")
    chart.text(32, 270, {"Month":"Monthly totals", "Week":"Seven-day totals", "Period":"Five-day totals"}[interval])
    chart.text(832, 270, f"Peak  ·  {peak:,} contributions", end=True)
    chart.save(name)
    return sum(buckets.values())


def language_chart(sizes, repos):
    total = sum(sizes.values())
    top = sizes.most_common(8)
    rest = total - sum(value for _, value in top)
    if rest:
        top.append(("Other", rest))
    chart = Chart("LANGUAGES   /   PUBLIC CODE", 97 + 36*len(top))
    chart.text(832, 34, f"{repos} repositories  ·  {TODAY:%d %b %Y}", end=True)
    for i, (lang, count) in enumerate(top):
        y = 74+i*36
        chart.text(32, y, lang, 18, "#ffffff")
        chart.rect(190, y-13, 520, 14, "#263846")
        chart.rect(190, y-13, 520*count/total, 14, "#64dfbe" if i < 3 else "#86bbf8", lang)
        chart.text(832, y, f"{count/total:.2%}", 18, "#ffffff", True)
    chart.text(32, 74+36*len(top), "Share of language bytes measured by GitHub · excludes forks and this profile")
    chart.save("languages")


start, sizes, repos = languages()
days = calendar(start)
language_chart(sizes, repos)
activity(days[-180:], "activity", "LAST 180 DAYS", "Period")
total = activity(days, "all-time", "ALL TIME", "Month")
lines = ["<!-- charts:start -->", "", "![Language percentages across public repositories](./assets/languages.svg)", "",
         "<details>", "<summary>All languages and percentages</summary>", "",
         "| Language | Share of code |", "| --- | ---: |"]
for lang, count in sizes.most_common():
    share = f"{count/sum(sizes.values()):.2%}"
    lines.append(f"| {lang} | {'&lt;0.01%' if share == '0.00%' else share} |")
lines += ["", "</details>", "", "## GitHub activity", "",
          "![Contributions over the last 180 days](./assets/activity.svg)", "",
          "Expand a period to see contributions, active days and the longest streak within it.", ""]


def selector(label, name, value):
    lines.extend(["<details>", f"<summary><b>{label}</b> · {value:,} contributions</summary>", "",
                  f"![{label} GitHub activity](./assets/{name}.svg)", "", "</details>", ""])


selector("All time", "all-time", total)
for year in range(TODAY.year, start.year-1, -1):
    subset = [item for item in days if item[0].year == year]
    value = activity(subset, str(year), str(year), "Week")
    selector(str(year), str(year), value)
lines += ["<!-- charts:end -->"]
readme = Path("README.md")
before, body = readme.read_text().split("<!-- charts:start -->")
_, after = body.split("<!-- charts:end -->")
readme.write_text(before + "\n".join(lines) + after)
