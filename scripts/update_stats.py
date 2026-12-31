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
svg=f"""<svg xmlns="http://www.w3.org/2000/svg" width="400" height="165" viewBox="0 0 495 195">
<rect width="495" height="195" rx="8" fill="#1e1e2e"/>
<text x="25" y="38" font-family="Segoe UI, Arial" font-size="18" font-weight="600" fill="#89dceb">kushi32's GitHub Stats</text>
<g font-family="Segoe UI, Arial" font-size="14" fill="#cdd6f4">
<text x="25" y="72">⭐ Total Stars Earned:</text><text x="330" y="72" font-weight="700">{stars}</text>
<text x="25" y="102">⏰ Total Commits:</text><text x="330" y="102" font-weight="700">{commits}</text>
<text x="25" y="132">🔀 Total PRs:</text><text x="330" y="132" font-weight="700">{prs}</text>
<text x="25" y="162">🐛 Total Issues:</text><text x="330" y="162" font-weight="700">{issues}</text>
</g>
<circle cx="425" cy="105" r="42" fill="none" stroke="#45475a" stroke-width="7"/>
<circle cx="425" cy="105" r="42" fill="none" stroke="#cba6f7" stroke-width="7" stroke-dasharray="180 264" transform="rotate(-90 425 105)"/>
<text x="425" y="114" text-anchor="middle" font-family="Segoe UI, Arial" font-size="26" font-weight="700" fill="#cba6f7">B+</text>
</svg>"""
open("assets/github-stats.svg","w").write(svg)
total_lang=sum(v for k,v in top) or 1
colors={"Python":"#3572A5","HTML":"#e34c26","JavaScript":"#f1e05a","TypeScript":"#3178c6","CSS":"#563d7c"}
bars=""; x=25
for k,v in top:
    w=445*v/total_lang
    bars+=f'<rect x="{x}" y="64" width="{w}" height="10" fill="{colors.get(k,"#89dceb")}"/>'; x+=w
labels="".join(f'<circle cx="{32+(i%2)*220}" cy="{102+(i//2)*34}" r="6" fill="{colors.get(k,"#89dceb")}"/><text x="{46+(i%2)*220}" y="{107+(i//2)*34}" font-family="Segoe UI, Arial" font-size="14" fill="#cdd6f4">{k} {v/total_lang*100:.1f}%</text>' for i,(k,v) in enumerate(top))
lang_svg=f"""<svg xmlns="http://www.w3.org/2000/svg" width="400" height="165" viewBox="0 0 495 195"><rect width="495" height="195" rx="8" fill="#1e1e2e"/><text x="25" y="38" font-family="Segoe UI, Arial" font-size="18" font-weight="600" fill="#89dceb">Top Languages</text>{bars}{labels}</svg>"""
open("assets/top-languages.svg","w").write(lang_svg)
print(stars,commits,prs,issues,top)
