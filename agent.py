#!/usr/bin/env python3
"""Personal AI-news & opportunity scout agent for Fly.io Sprites (Hack-mas 2026).
GitHub Sprites connector gives repo access. If OPENROUTER_API_KEY is set,
uses the free openrouter/free model; otherwise an extractive digest.
"""
import datetime, json, os, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'hackmas-agent'})
    return json.load(urllib.request.urlopen(req, timeout=30))

def stories():
    d = get('https://hn.algolia.com/api/v1/search?query=AI%20agent&tags=story&hitsPerPage=10')
    return [(h['title'], h.get('url') or 'https://news.ycombinator.com/item?id=' + h['objectID'], h.get('points') or 0) for h in d['hits']]

def summarize(items):
    key = os.environ.get('OPENROUTER_API_KEY')
    if not key:
        return 'Extractive digest (set OPENROUTER_API_KEY, free openrouter/free, for an LLM summary).'
    body = json.dumps({'model': os.environ.get('MODEL', 'openrouter/free'), 'messages': [{'role': 'user', 'content': 'Short Chinese brief on AI news and money-making opportunities: ' + str(items)}]}).encode()
    req = urllib.request.Request('https://openrouter.ai/api/v1/chat/completions', data=body, headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req, timeout=120))['choices'][0]['message']['content']

def main():
    items = stories()
    lines = ['# AI daily ' + datetime.date.today().isoformat(), '', summarize(items), '', '## Signals']
    lines += ['- [' + t + '](' + u + ') (' + str(p) + ' pts)' for t, u, p in items]
    lines += ['', '## Opportunity radar', '- Turn top signals into a small tool/content/automation service; validate willingness to pay first.']
    out = chr(10).join(lines) + chr(10)
    open('report.md', 'w').write(out)
    print(out)

if __name__ == '__main__':
    main()
