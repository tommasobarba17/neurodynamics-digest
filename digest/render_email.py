"""Render one issue of Tom's digest from issues/<nnn>.json into an email-safe HTML file and a plain-text twin.

Usage: python3 render_email.py issues/001.json
Writes issues/001.html and issues/001.txt next to the JSON. All styling is inline so Gmail and Outlook keep it.
"""
import html, json, os, sys

FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
INK, MUTED, RULE, ACCENT, TAGBG = "#1f2328", "#5b6470", "#e3e6ea", "#6b3fa0", "#f1ebf8"


def esc(s):
    return html.escape(s or "", quote=True)


def item_html(it):
    tag = (f'<span style="display:inline-block;background:{TAGBG};color:{ACCENT};font-size:11px;font-weight:600;'
           f'letter-spacing:.03em;text-transform:uppercase;padding:1px 6px;border-radius:3px;margin-left:6px;">{esc(it["tag"])}</span>'
           if it.get("tag") else "")
    why = (f'<p style="margin:6px 0 0;font-size:14px;line-height:1.5;color:{INK};"><b style="color:{ACCENT};">Why it matters for you.</b> {esc(it["why"])}</p>'
           if it.get("why") else "")
    return (f'<div style="margin:0 0 22px;">'
            f'<a href="{esc(it["url"])}" style="font-size:16px;font-weight:600;line-height:1.35;color:{INK};text-decoration:none;">{esc(it["title"])}</a>{tag}'
            f'<div style="font-size:13px;color:{MUTED};margin:3px 0 6px;">{esc(it.get("byline"))}</div>'
            f'<p style="margin:0;font-size:14px;line-height:1.55;color:{INK};">{esc(it["summary"])}</p>{why}</div>')


def render(c):
    secs = []
    for i, s in enumerate(c["sections"], 1):
        note = f'<p style="margin:-6px 0 14px;font-size:13px;color:{MUTED};">{esc(s["note"])}</p>' if s.get("note") else ""
        secs.append(f'<h2 style="font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:{ACCENT};'
                    f'border-top:1px solid {RULE};padding-top:18px;margin:26px 0 14px;">{i}. {esc(s["title"])}</h2>{note}'
                    + "".join(item_html(it) for it in s["items"]))
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            f'<title>{esc(c["name"])} #{esc(c["issue"])}</title></head>'
            f'<body style="margin:0;padding:0;background:#ffffff;">'
            f'<div style="max-width:680px;margin:0 auto;padding:24px 20px 40px;font-family:{FONT};color:{INK};">'
            f'<div style="font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:{MUTED};">{esc(c["name"])} · Issue {esc(c["issue"])}</div>'
            f'<h1 style="font-size:24px;line-height:1.25;margin:6px 0 4px;">{esc(c["headline"])}</h1>'
            f'<div style="font-size:13px;color:{MUTED};margin-bottom:16px;">{esc(c["date_line"])}</div>'
            + "".join(f'<p style="font-size:15px;line-height:1.6;margin:0 0 12px;">{esc(p)}</p>' for p in c["intro"])
            + "".join(secs)
            + f'<div style="border-top:1px solid {RULE};margin-top:28px;padding-top:14px;font-size:12px;line-height:1.5;color:{MUTED};">'
            + "".join(f'<p style="margin:0 0 8px;">{esc(p)}</p>' for p in c["footer"])
            + '</div></div></body></html>')


def render_text(c):
    L = [f'{c["name"]} · Issue {c["issue"]}', c["headline"], c["date_line"], ""] + [p + "\n" for p in c["intro"]]
    for i, s in enumerate(c["sections"], 1):
        L += [f'{i}. {s["title"].upper()}', ""]
        for it in s["items"]:
            L += [it["title"] + (f' [{it["tag"]}]' if it.get("tag") else ""), it.get("byline", ""), it["url"], it["summary"]]
            if it.get("why"):
                L.append("Why it matters for you. " + it["why"])
            L.append("")
    L += [""] + c["footer"]
    return "\n".join(L)


if __name__ == "__main__":
    src = sys.argv[1]
    c = json.load(open(src, encoding="utf-8"))
    base = os.path.splitext(src)[0]
    open(base + ".html", "w", encoding="utf-8").write(render(c))
    open(base + ".txt", "w", encoding="utf-8").write(render_text(c))
    n = sum(len(s["items"]) for s in c["sections"])
    print(f"wrote {base}.html ({os.path.getsize(base + '.html') // 1024} KB) and {base}.txt; {n} items in {len(c['sections'])} sections")
