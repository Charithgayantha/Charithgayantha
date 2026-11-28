import os, json, urllib.request, html
from collections import Counter
from pathlib import Path
user='Charithgayantha'
headers={'Accept':'application/vnd.github+json','User-Agent':'profile-metrics'}
if os.getenv('GITHUB_TOKEN'): headers['Authorization']='Bearer '+os.environ['GITHUB_TOKEN']
repos=[]
for page in range(1,101):
    url=f'https://api.github.com/users/{user}/repos?per_page=100&page={page}&type=owner'
    with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=30) as response: batch=json.load(response)
    repos.extend(batch)
    if len(batch)<100: break
repos=[r for r in repos if not r.get('private') and not r.get('fork')]
langs=Counter(r['language'] for r in repos if r.get('language'))
metrics=[('PUBLIC REPOS',len(repos)),('STARS',sum(r['stargazers_count'] for r in repos)),('FORKS',sum(r['forks_count'] for r in repos))]
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="240" viewBox="0 0 1000 240"><title>Public repository analytics</title><rect x="1" y="1" width="998" height="238" rx="15" fill="#10151d" stroke="#56303a"/><g font-family="Arial" fill="#f5f6fa"><text x="28" y="33" font-size="17" fill="#f87181">PUBLIC REPOSITORY ANALYTICS</text>']
for i,(label,value) in enumerate(metrics):
    x=28+i*200
    parts.append(f'<rect x="{x}" y="56" width="185" height="104" rx="10" fill="#1b202b"/><text x="{x+15}" y="82" font-size="13" fill="#a6adbb">{label}</text><text x="{x+15}" y="131" font-size="38" font-weight="bold">{value}</text>')
parts.append('<text x="650" y="58" font-size="14" fill="#f87181">PRIMARY LANGUAGES BY REPO</text>')
for i,(lang,count) in enumerate(langs.most_common(4)):
    y=85+i*30; width=round(150*count/max(langs.values()))
    parts.append(f'<text x="650" y="{y}" font-size="13">{html.escape(lang)}</text><rect x="790" y="{y-10}" width="{width}" height="10" rx="4" fill="#e65368"/><text x="955" y="{y}" font-size="13">{count}</text>')
parts.append('<text x="28" y="204" font-size="13" fill="#a6adbb">Public owned repositories only · Forked repositories excluded</text></g></svg>')
Path('assets/metrics.svg').write_text(''.join(parts))
