import json
import re
import requests
from bs4 import BeautifulSoup

USERNAME = "TarunMrthy"
URL = f"https://github.com/users/{USERNAME}/contributions"

resp = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=20)
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")

tooltips = {}
for tip in soup.find_all("tool-tip"):
    target = tip.get("for")
    if target:
        text = tip.get_text(" ", strip=True)
        m = re.search(r"(\d+)\s+contribution", text)
        tooltips[target] = int(m.group(1)) if m else 0

days = []
for cell in soup.select("td[data-date]"):
    date = cell.get("data-date")
    level = int(cell.get("data-level", "0"))
    cid = cell.get("id", "")
    count = tooltips.get(cid, 0)
    days.append({"date": date, "count": count, "level": level})

days.sort(key=lambda d: d["date"])

total = sum(d["count"] for d in days)
longest = 0
streak = 0
for d in days:
    if d["count"] > 0:
        streak += 1
        longest = max(longest, streak)
    else:
        streak = 0

current = 0
for d in reversed(days):
    if d["count"] > 0:
        current += 1
    elif current > 0:
        break

best_day = max(days, key=lambda d: d["count"]) if days else {"date": "", "count": 0}

payload = {
    "username": USERNAME,
    "total": total,
    "current_streak": current,
    "longest_streak": longest,
    "best_day": best_day,
    "days": days,
}

with open("data/contributions.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2)