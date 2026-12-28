#!/usr/bin/env python3
"""Publish scheduled articles whose time has come, in English and Chinese.

Each entry in scheduled/schedule.json has a publish time, English card details,
and Chinese card details under "zh". When the time has passed, this script moves
scheduled/<file> to articles/<file> and zh/scheduled/<file> to zh/articles/<file>,
and adds a card to the top of articles.html and zh/articles.html. Run by
.github/workflows/publish-articles.yml; safe to run any number of times.
"""
import html, json, os, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHED = os.path.join(ROOT, 'scheduled', 'schedule.json')
esc = lambda s: html.escape(s, quote=False)

def card(e, d):
    return (f'<a class="post" href="articles/{e["file"]}"><span class="art cn{" red" if e.get("red") else ""}" aria-hidden="true">{esc(e["glyph"])}</span>'
            f'<div><h2>{esc(d["title"])}</h2><p>{esc(d["summary"])}</p><small>{esc(d["date"])} · {esc(d["read"])}</small></div></a>')

def publish_one(lang_dir, e, d):
    """Move one article in one language and add its card. Returns True if anything changed."""
    base = os.path.join(ROOT, lang_dir)
    src, dst = os.path.join(base, 'scheduled', e['file']), os.path.join(base, 'articles', e['file'])
    list_path = os.path.join(base, 'articles.html')
    changed = False
    if os.path.exists(src):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        os.replace(src, dst); changed = True
    page = open(list_path, encoding='utf-8').read()
    if os.path.exists(dst) and f'href="articles/{e["file"]}"' not in page:
        page = page.replace('<div class="list">', '<div class="list">' + card(e, d), 1)
        open(list_path, 'w', encoding='utf-8').write(page); changed = True
    return changed

def main():
    now = datetime.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else datetime.now(timezone.utc)
    entries = json.load(open(SCHED, encoding='utf-8'))
    published, remaining = [], []
    for e in sorted(entries, key=lambda e: e['publish']):
        if datetime.fromisoformat(e['publish']) > now:
            remaining.append(e); continue
        en = publish_one('', e, e)
        zh = publish_one('zh', e, e['zh']) if e.get('zh') else False
        if en or zh: published.append(e['title'])
    if len(remaining) != len(entries):
        with open(SCHED, 'w', encoding='utf-8') as f:
            json.dump(remaining, f, ensure_ascii=False, indent=1); f.write('\n')
    print('\n'.join('Published: ' + t for t in published) or 'Nothing due.')

if __name__ == '__main__':
    main()
