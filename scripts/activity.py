"""Render a GitHub contribution chart from aggregate calendar data."""
from datetime import date
from html import escape
import json
from pathlib import Path
import subprocess

query = """
query {
  user(login:"amangit1314") {
    contributionsCollection {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
  }
}
"""
data = json.loads(subprocess.check_output(["gh", "api", "graphql", "-f", "query=" + query]))
calendar = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
days = [d for w in calendar["weeks"] for d in w["contributionDays"]][-180:]
dates = [date.fromisoformat(d["date"]) for d in days]
counts = [d["contributionCount"] for d in days]
if len(counts) != 180 or (dates[-1] - dates[0]).days != 179:
    raise ValueError("Incomplete contribution history")
periods = [sum(counts[i:i+5]) for i in range(0, 180, 5)]
streak = best = 0
for count in counts:
    streak = streak + 1 if count else 0
    best = max(streak, best)
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 864 290" width="864" height="290" role="img">',
       '<title>GitHub contributions for Aman Soni over 180 days</title>',
       '<rect width="864" height="290" rx="16" fill="#101923"/>',
       '<g font-family="Segoe UI,Arial,sans-serif">']

def label(x, y, content, size=14, color="#b9cad9", anchor="start"):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{escape(str(content))}</text>')

label(32, 32, "GITHUB   /   180 DAYS", 14, "#62e1bc")
label(832, 32, dates[0].strftime("%d %b %Y") + " – " + dates[-1].strftime("%d %b %Y"), anchor="end")
for i, (value, name) in enumerate([(sum(counts), "Contributions"), (sum(c>0 for c in counts), "Active days"), (best, "Longest streak · days")]):
    label(32+270*i, 80, value, 34, "#ffffff")
    label(32+270*i, 104, name, 16)
peak = max(max(periods), 1)
for i, count in enumerate(periods):
    x = 32+22*i
    h = max(3, round(105*count/peak))
    fill = "#64dfbe" if count else "#344757"
    svg.append(f'<rect x="{x}" y="{235-h}" width="16" height="{h}" rx="3" fill="{fill}"><title>{dates[5*i]} · {count} contributions in five days</title></rect>')
label(32, 266, "Each bar covers five days")
label(832, 266, f"Peak  ·  {max(periods)} contributions", anchor="end")
svg.append("</g></svg>")
Path("assets/activity.svg").write_text("\n".join(svg)+"\n")
