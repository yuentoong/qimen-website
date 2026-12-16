#!/usr/bin/env python3
"""Publish scheduled articles whose time has come.

Each entry in scheduled/schedule.json has a publish time. When that time has
passed, this script moves the article from scheduled/ to articles/ and adds its
card to the top of the list in articles.html. Run by the GitHub Actions
workflow .github/workflows/publish-articles.yml; safe to run any number of times.
"""
import html, json, os, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHED = os.path.join(ROOT, 'scheduled', 'schedule.json')

def main():
    now = datetime.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else datetime.now(timezone.utc)
    entries = json.load(open(SCHED, encoding='utf-8'))
    list_path = os.path.join(ROOT, 'articles.html')
    page = open(list_path, encoding='utf-8').read()
    published = []
    for e in sorted(entries, key=lambda e: e['publish']):
        src = os.path.join(ROOT, 'scheduled', e['file'])
        dst = os.path.join(ROOT, 'articles', e['file'])
        if datetime.fromisoformat(e['publish']) > now or not os.path.exists(src):
            continue
        os.replace(src, dst)
        esc = lambda s: html.escape(s, quote=False)
        card = (f'<a class="post" href="articles/{e["file"]}"><span class="art cn{" red" if e.get("red") else ""}" aria-hidden="true">{esc(e["glyph"])}</span>'
                f'<div><h2>{esc(e["title"])}</h2><p>{esc(e["summary"])}</p><small>{esc(e["date"])} · {esc(e["read"])}</small></div></a>')
        if f'href="articles/{e["file"]}"' not in page:
            page = page.replace('<div class="list">', '<div class="list">' + card, 1)
        published.append(e['title'])
    if published:
        open(list_path, 'w', encoding='utf-8').write(page)
        remaining = [e for e in entries if os.path.exists(os.path.join(ROOT, 'scheduled', e['file']))]
        json.dump(remaining, open(SCHED, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        open(SCHED, 'a', encoding='utf-8').write('\n')
    print('\n'.join('Published: ' + t for t in published) or 'Nothing due.')

if __name__ == '__main__':
    main()
