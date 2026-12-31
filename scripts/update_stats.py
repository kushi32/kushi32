import json, urllib.request, os
user="kushi32"; token=os.environ.get("GITHUB_TOKEN","")
def get(url):
    req=urllib.request.Request(url,headers={"Accept":"application/vnd.github+json","User-Agent":"stats",**({"Authorization":f"Bearer {token}"} if token else {})})
    with urllib.request.urlopen(req) as r: return json.load(r)
repos=[]; page=1
while True:
    d=get(f"https://api.github.com/users/{user}/repos?per_page=100&page={page}")
    if not d: break
    repos+=d; page+=1
stars=sum(r["stargazers_count"] for r in repos)
langs={}
for r in repos:
    if r.get("language"): langs[r["language"]]=langs.get(r["language"],0)+1
prs=get(f"https://api.github.com/search/issues?q=author:{user}+type:pr")["total_count"]
issues=get(f"https://api.github.com/search/issues?q=author:{user}+type:issue")["total_count"]
commits=get(f"https://api.github.com/search/commits?q=author:{user}")["total_count"]
top=sorted(langs.items(),key=lambda x:-x[1])[:5]
lang_text=" · ".join(f"{k} {v}" for k,v in top) or "Python"
def card(title,lines,path):
    rows="".join(f'<text x="28" y="{86+i*34}" font-family="Verdana" font-size="17" fill="#cdd6f4">{line}</text>' for i,line in enumerate(lines))
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="220" viewBox="0 0 420 220"><rect width="420" height="220" rx="14" fill="#1e1e2e"/><text x="28" y="44" font-family="Verdana" font-size="21" font-weight="bold" fill="#f5c2e7">{title}</text>{rows}</svg>'
    open(path,"w").write(svg)
card("kushi32's GitHub Stats",[f"Total Stars Earned: {stars}",f"Total Commits: {commits}",f"Total PRs: {prs}",f"Total Issues: {issues}"],"assets/github-stats.svg")
card("Top Languages",[lang_text],"assets/top-languages.svg")
print(stars,commits,prs,issues,top)
