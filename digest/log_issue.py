"""Record a sent issue in sent-log.md and archive/items.jsonl.

Usage: python3 log_issue.py issues/001.json "SENT 21 Dec 2026 07:12 UK to tb21@ic.ac.uk" "Psychedelic Research Digest #1: ..."
Run it once per issue, after sending (or with a FAILED status if the send failed).
Any "private_note" fields (conflict notes meant for the email only) are then removed from the JSON and the .html/.txt are re-rendered, because the repo is public.
"""
import datetime as dt, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
src, status, subject = sys.argv[1], sys.argv[2], sys.argv[3]
c = json.load(open(src, encoding="utf-8"))
num = str(c["issue"]).split()[0]
today = dt.date.today()

lines = [f"\n## Issue #{c['issue']} ({today.strftime('%a %d %b %Y')}, {c['date_line']})", f"EMAIL STATUS: {status}", f"- Subject: {subject}"]
rows = []
for s in c["sections"]:
    for it in s["items"]:
        venue_date = it.get("byline", "").split(" · ")[-2:]
        lines.append(f"- [{num}] {it['title']} ({', '.join(venue_date)}). {it['url']}")
        m = re.search(r"10\.\d{4,9}/\S+", it["url"])
        rows.append({"issue": num, "issue_date": str(today), "section": s["title"], "title": it["title"],
                     "doi": m.group(0) if m else "", "url": it["url"],
                     "venue": venue_date[0] if len(venue_date) == 2 else "", "date": venue_date[-1] if venue_date else "",
                     "tag": it.get("tag", "")})

with open(os.path.join(HERE, "sent-log.md"), "a", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
with open(os.path.join(HERE, "archive", "items.jsonl"), "a", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(f"logged {len(rows)} items for issue {num}")

# Private notes were for the email only; strip them from the files that get committed to the public repo.
posts = c.get("posts") or []
if any("private_note" in x for x in [it for s in c["sections"] for it in s["items"]] + posts):
    for x in [it for s in c["sections"] for it in s["items"]] + posts:
        x.pop("private_note", None)
    with open(src, "w", encoding="utf-8") as f:
        json.dump(c, f, ensure_ascii=False, indent=1)
        f.write("\n")
    subprocess.run([sys.executable, os.path.join(HERE, "render_email.py"), src], check=True)
    print("removed private notes from the saved issue files")
