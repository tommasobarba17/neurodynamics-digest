"""Render one issue of Tom's digest from issues/<nnn>.json into an email-safe HTML file and a plain-text twin.

Usage: python3 render_email.py issues/001.json
Writes issues/001.html and issues/001.txt next to the JSON. An optional "posts" list (paper, heading, subheading, text, url, hashtags, optional note and private_note) is rendered at the end as "Post ideas for this week"; see post-style.md. Styling sits in one <style> block with short class names so the HTML stays small enough to pass to the Gmail tool.
"""
import html, json, os, sys

FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
INK, MUTED, RULE, ACCENT, TAGBG = "#1f2328", "#5b6470", "#e3e6ea", "#6b3fa0", "#f1ebf8"


def esc(s):
    return html.escape(s or "", quote=True)


CSS = (f"body{{margin:0;padding:0;background:#fff}}"
       f".w{{max-width:680px;margin:0 auto;padding:24px 20px 40px;font-family:{FONT};color:{INK}}}"
       f".k{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:{MUTED}}}"
       f"h1{{font-size:24px;line-height:1.25;margin:6px 0 4px}}"
       f".d,.b{{font-size:13px;color:{MUTED}}}.d{{margin-bottom:16px}}.b{{margin:3px 0 6px}}"
       f".i{{font-size:15px;line-height:1.6;margin:0 0 12px}}"
       f"h2{{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:{ACCENT};border-top:1px solid {RULE};padding-top:18px;margin:26px 0 14px}}"
       f".n{{margin:-6px 0 14px;font-size:13px;color:{MUTED}}}.it{{margin:0 0 22px}}"
       f"a.t{{font-size:16px;font-weight:600;line-height:1.35;color:{INK};text-decoration:none}}"
       f".g{{background:{TAGBG};color:{ACCENT};font-size:11px;font-weight:600;text-transform:uppercase;padding:1px 6px;margin-left:6px}}"
       f".s,.y{{font-size:14px;line-height:1.55;color:{INK};margin:0}}.y{{margin-top:6px}}.y b{{color:{ACCENT}}}"
       f".f{{border-top:1px solid {RULE};margin-top:28px;padding-top:14px;font-size:12px;line-height:1.5;color:{MUTED}}}.f p{{margin:0 0 8px}}"
       f".po{{border:1px solid {RULE};background:#fafafa;padding:14px 16px;margin:0 0 22px}}.po h3{{font-size:15px;margin:0 0 8px}}"
       f".cv{{font-size:13px;line-height:1.5;margin:0 0 10px}}.cv b{{color:{ACCENT}}}"
       f".pt{{white-space:pre-wrap;font-size:14px;line-height:1.55;margin:0;padding-top:10px;border-top:1px dashed {RULE}}}")


def item_html(it):
    tag = f'<span class="g">{esc(it["tag"])}</span>' if it.get("tag") else ""
    why = f'<p class="y"><b>Why it matters for you.</b> {esc(it["why"])}</p>' if it.get("why") else ""
    if it.get("private_note"):
        why += f'<p class="y"><i>{esc(it["private_note"])}</i></p>'
    return (f'<div class="it"><a class="t" href="{esc(it["url"])}">{esc(it["title"])}</a>{tag}'
            f'<div class="b">{esc(it.get("byline"))}</div><p class="s">{esc(it["summary"])}</p>{why}</div>')


def post_text(p):
    return f'{p["text"].strip()}\n\n{p["url"]}\n\n{p["hashtags"]}'


def posts_html(c):
    if not c.get("posts"):
        return ""
    out = ['<h2>Post ideas for this week</h2><p class="n">Two ready-to-paste options in two different styles, with the heading and subheading for the Canva image.</p>']
    for k, p in enumerate(c["posts"], 1):
        note = "".join(f'<p class="cv"><i>{esc(p[k])}</i></p>' for k in ("private_note", "note") if p.get(k))
        out.append(f'<div class="po"><h3>Option {k}: {esc(p["paper"])}</h3>{note}'
                   f'<p class="cv"><b>Canva heading:</b> {esc(p["heading"])}<br><b>Canva subheading:</b> {esc(p["subheading"])}</p>'
                   f'<p class="pt">{esc(post_text(p))}</p></div>')
    return "".join(out)


def render(c):
    secs = []
    for i, s in enumerate(c["sections"], 1):
        note = f'<p class="n">{esc(s["note"])}</p>' if s.get("note") else ""
        secs.append(f'<h2>{i}. {esc(s["title"])}</h2>{note}' + "".join(item_html(it) for it in s["items"]))
    secs.append(posts_html(c))
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            f'<title>{esc(c["name"])} #{esc(c["issue"])}</title><style>{CSS}</style></head><body><div class="w">'
            f'<div class="k">{esc(c["name"])} · Issue {esc(c["issue"])}</div><h1>{esc(c["headline"])}</h1>'
            f'<div class="d">{esc(c["date_line"])}</div>'
            + "".join(f'<p class="i">{esc(p)}</p>' for p in c["intro"]) + "".join(secs)
            + '<div class="f">' + "".join(f'<p>{esc(p)}</p>' for p in c["footer"]) + '</div></div></body></html>')


def render_text(c):
    L = [f'{c["name"]} · Issue {c["issue"]}', c["headline"], c["date_line"], ""] + [p + "\n" for p in c["intro"]]
    for i, s in enumerate(c["sections"], 1):
        L += [f'{i}. {s["title"].upper()}', ""]
        for it in s["items"]:
            L += [it["title"] + (f' [{it["tag"]}]' if it.get("tag") else ""), it.get("byline", ""), it["url"], it["summary"]]
            if it.get("why"):
                L.append("Why it matters for you. " + it["why"])
            L.append("")
    for k, p in enumerate(c.get("posts") or [], 1):
        L += [f'POST IDEA, OPTION {k}: {p["paper"]}', f'Canva heading: {p["heading"]}', f'Canva subheading: {p["subheading"]}', "", post_text(p), ""]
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
