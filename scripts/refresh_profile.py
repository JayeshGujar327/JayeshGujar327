"""Generate repository-local profile graphics using public data. Python stdlib only."""
import argparse
import collections
import datetime as dt
import html
import json
import math
import os
import re
import shutil
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets/profile"
README = ROOT / "README.md"
USER = os.getenv("PROFILE_USER", "JayeshGujar327")
LEET = os.getenv("LEETCODE_USER", "Jayesh327")
GH = os.getenv("GH_TOKEN", "")
WAKA = os.getenv("WAKATIME_TOKEN", "")
INK = "#E8EFFF"
MUTED = "#99A9C7"
PANEL = "#111B2D"
LINE = "#273752"
ACCENTS = ["#60A5FA", "#A78BFA", "#2DD4BF", "#FBBF24", "#F472B6", "#38BDF8", "#94A3B8"]
FONT = "system-ui, -apple-system, Segoe UI, sans-serif"

def esc(v):
    return html.escape(str(v), quote=True)

def tx(x, y, val, size=15, color=INK, weight=400, anchor="start"):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{esc(val)}</text>'

def rect(x, y, w, h, color=PANEL, radius=12, stroke=LINE):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}" stroke="{stroke}"/>'

def document(w, h, title, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<title>{esc(title)}</title><defs><linearGradient id="bg"><stop stop-color="#0B1220"/><stop offset="1" stop-color="#1A2040"/></linearGradient><linearGradient id="accent"><stop stop-color="#38BDF8"/><stop offset="1" stop-color="#A78BFA"/></linearGradient></defs>
<rect width="{w}" height="{h}" rx="18" fill="url(#bg)"/><rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="18" fill="none" stroke="{LINE}"/>{body}</svg>'''

def save_svg(name, w, h, title, body):
    out = document(w, h, title, body)
    ET.fromstring(out)
    (ASSETS / name).write_text(out + "\n", encoding="utf-8")

def placeholder(name, title, message, height=150):
    if not (ASSETS / name).exists():
        save_svg(name, 960, height, title, tx(32, 45, title, 23, INK, 700) + tx(32, 83, message, 15, MUTED))

def static_assets():
    ASSETS.mkdir(parents=True, exist_ok=True)
    # Original animated header; no external dependencies.
    hero = '<g opacity=".35">'
    for x in range(520, 970, 28):
        hero += f'<path d="M{x} 0 V228" stroke="#36456D"/>'
    for y in range(0, 230, 28):
        hero += f'<path d="M520 {y} H960" stroke="#36456D"/>'
    hero += '</g><path d="M545 170 L615 100 L680 148 L742 65 L805 116 L915 40" fill="none" stroke="#60A5FA" stroke-width="2" opacity=".5"/><circle r="5" fill="#5EEAD4"><animateMotion dur="7s" repeatCount="indefinite" path="M545 170 L615 100 L680 148 L742 65 L805 116 L915 40"/></circle>'
    hero += '<rect x="30" y="32" width="8" height="160" rx="4" fill="url(#accent)"/>'
    hero += tx(61, 66, "BUILD  /  LEARN  /  SHIP", 14, "#5EEAD4", 700)
    hero += tx(58, 124, "JAYESH GUJAR", 46, INK, 800)
    hero += tx(61, 158, "Java Full Stack Developer", 24, "#A5B4FC", 700)
    hero += tx(62, 190, "Engineering practical applications, one project at a time.", 15, MUTED)
    save_svg("hero.svg", 960, 228, "Jayesh Gujar | Java Full Stack Developer", hero)
    term = rect(19, 18, 922, 172, "#0B1220", 12)
    for i,c in enumerate(["#F87171","#FBBF24","#34D399"]):
        term += f'<circle cx="{37+i*19}" cy="35" r="5" fill="{c}"/>'
    term += tx(480, 39, "jayesh@developer:~", 12, MUTED, 500, "middle")
    for y, prompt, desc in [
        (70, "$ whoami", "Java Full Stack Developer"),
        (101, "$ stack", "Java / Spring Boot / React / MongoDB / MySQL"),
        (132, "$ current_focus", "AI integration + scalable APIs + real-world projects"),
        (163, "$ status", "Open to internship and developer opportunities"),
    ]:
        term += tx(43, y, prompt, 14, "#5EEAD4", 700) + tx(225, y, desc, 15, INK, 500)
    term += '<rect x="850" y="151" width="9" height="16" fill="#5EEAD4"><animate attributeName="opacity" values="1;0;1" dur="1.2s" repeatCount="indefinite"/></rect>'
    save_svg("terminal.svg", 960, 208, "Developer terminal", term)
    stack = ""
    tiles = [("Jv","Java","#FB923C"),("SB","Spring Boot","#6EE7B7"),("Re","React","#67E8F9"),("TS","TypeScript","#60A5FA"),("DB","MongoDB","#86EFAC"),("SQL","MySQL","#FBBF24"),("JS","Node.js","#4ADE80"),("Git","Git","#FCA5A5"),("API","REST API","#A78BFA"),("PM","Postman","#FB923C")]
    for i,(short,name,c) in enumerate(tiles):
        x = 18 + (i%5)*188
        y = 16 + (i//5)*76
        stack += rect(x,y,170,62) + rect(x+11,y+11,43,40,"#202C44",8,"none") + tx(x+32,y+36,short,15,c,800,"middle") + tx(x+64,y+36,name,14,INK,600)
    save_svg("stack.svg", 960, 168, "Technology stack", stack)
    footer = tx(480,48,"BUILD.  LEARN.  DEPLOY.  IMPROVE.",18,"#A5B4FC",700,"middle")
    save_svg("footer.svg",960,80,"Build, learn, deploy, improve",footer)
    placeholder("dashboard.svg","GitHub developer dashboard","Run Refresh Developer Profile in GitHub Actions to populate real statistics.",210)
    placeholder("activity.svg","30-day activity graph","Awaiting the first successful contribution refresh.")
    placeholder("contribution-3d.svg","3D contribution calendar","Awaiting the first successful contribution refresh.",200)
    placeholder("pacman.svg","Contribution Pac-Man","The arcade animation will appear after its GitHub Actions job succeeds.",140)

def request(url, token="", payload=None, extra=None):
    headers = {"Accept": "application/json", "User-Agent": "Jayesh-profile-refresh/1.0"}
    if token:
        headers["Authorization"] = "Bearer " + token
    if extra:
        headers.update(extra)
    data = None
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    with urllib.request.urlopen(urllib.request.Request(url,data=data,headers=headers),timeout=25) as response:
        return json.load(response)

def github(endpoint):
    return request("https://api.github.com" + endpoint, GH, extra={"Accept":"application/vnd.github+json"})

def all_repos():
    result = []
    for page in range(1, 31):
        rows = github(f"/users/{urllib.parse.quote(USER,safe='')}/repos?type=owner&sort=pushed&direction=desc&per_page=100&page={page}")
        if not isinstance(rows,list):
            raise ValueError("Unexpected GitHub repository response")
        result.extend(rows)
        if len(rows)<100:
            return result
    raise ValueError("Repository pagination limit reached")

def calendar():
    query = """query($login:String!){user(login:$login){contributionsCollection{
       contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}
       totalCommitContributions totalPullRequestContributions totalIssueContributions
    }}}"""
    result = request("https://api.github.com/graphql", GH, {"query":query,"variables":{"login":USER}})
    if result.get("errors"):
        raise ValueError("GitHub contribution query returned errors")
    return result["data"]["user"]["contributionsCollection"]

def streaks(days):
    counts = [d["contributionCount"] for d in days]
    longest = run = 0
    for n in counts:
        run = run+1 if n else 0
        longest = max(longest,run)
    current=0
    for n in reversed(counts[:-1] if counts and counts[-1]==0 else counts):
        if not n:
            break
        current+=1
    return current,longest

def streak_card(days):
    current,longest=streaks(days)
    recent=days[-30:]
    b=tx(25,39,"GitHub streaks",24,INK,750)
    b+=tx(935,39,"GITHUB CONTRIBUTIONS",12,"#5EEAD4",700,"end")
    for i,(label,value) in enumerate([("CURRENT STREAK",current),("LONGEST STREAK",longest),("ACTIVE DAYS / 30",sum(d["contributionCount"]>0 for d in recent))]):
        x=24+i*307
        b+=rect(x,55,298,83)+tx(x+14,79,label,12,MUTED,600)+tx(x+14,117,str(value)+" days",27,ACCENTS[i],750)
    b+=tx(25,165,"Daily contributions · last 30 days",17,INK,700)
    for i,d in enumerate(recent):
        x=25+(i%15)*61; y=180+(i//15)*62
        n=d["contributionCount"]
        b+=rect(x,y,55,53,"#214B49" if n else PANEL,7)+tx(x+27,y+19,d["date"][5:],10,MUTED,500,"middle")+tx(x+27,y+40,n,17,"#5EEAD4" if n else MUTED,700,"middle")
    b+=tx(25,319,"Counts include eligible commits and other GitHub contributions, not commits alone.",12,MUTED)
    save_svg("streaks.svg",960,335,"GitHub streaks and daily contributions",b)

def dashboard(user,repos,coll):
    owned = [r for r in repos if not r.get("fork")]
    languages = collections.Counter(r["language"] for r in owned if r.get("language"))
    weeks = coll["contributionCalendar"]["weeks"] if coll else []
    days = sorted((d for w in weeks for d in w["contributionDays"]), key=lambda d:d["date"])
    current,longest=streaks(days) if coll else ("—","—")
    total=coll["contributionCalendar"]["totalContributions"] if coll else "—"
    fmt=lambda n: f"{n:,}" if isinstance(n,int) else n
    metrics = [
        ("PUBLIC REPOS",len(repos)), ("FOLLOWERS",user["followers"]),
        ("STARS ON OWN REPOS",sum(r.get("stargazers_count",0) for r in owned)),
        ("CONTRIBUTIONS / 1Y",total)]
    b=tx(25,39,"GitHub overview",24,INK,750)+tx(935,37,"PUBLIC DATA",12,"#5EEAD4",700,"end")
    for i,(label,value) in enumerate(metrics):
        x=24+i*231
        b+=rect(x,55,218,88)+tx(x+14,81,label,11,MUTED,600)+tx(x+14,119,fmt(value),30,ACCENTS[i],800)
    b+=rect(24,159,556,232)+tx(42,190,"Primary languages",18,INK,700)+tx(42,211,"Non-forked public repositories · by repository count",12,MUTED)
    groups=languages.most_common(5)
    if len(languages)>5: groups.append(("Other",sum(languages.values())-sum(v for _,v in groups)))
    total_lang=sum(languages.values())
    x=42
    for i,(lang,n) in enumerate(groups):
        width=517*n/total_lang
        b+=rect(round(x,2),225,round(width,2),12,ACCENTS[i],3,"none"); x+=width
        y=260+(i//2)*41; lx=42+(i%2)*260
        b+=rect(lx,y-10,10,10,ACCENTS[i],3,"none")+tx(lx+17,y,lang,13,INK,600)+tx(lx+230,y,f"{n/total_lang:.0%}",13,MUTED,500,"end")
    if not groups: b+=tx(42,253,"No primary languages reported.",14,MUTED)
    b+=rect(594,159,342,232)+tx(612,190,"Activity milestones",18,INK,700)
    for i,(label,value) in enumerate([("Commit contributions",coll["totalCommitContributions"] if coll else "—"),("Pull requests",coll["totalPullRequestContributions"] if coll else "—"),("Current streak (days)",current),("Longest streak (days)",longest)]):
        y=225+i*43
        b+=tx(613,y,label,14,MUTED)+tx(915,y,fmt(value),18,ACCENTS[i],750,"end")
    b+=tx(935,413,"GitHub API · contribution metrics cover the returned one-year calendar",11,MUTED,400,"end")
    save_svg("dashboard.svg",960,428,"Public GitHub statistics and activity milestones",b)
    if not coll: return
    streak_card(days)
    # Last 30 days line chart
    d=days[-30:]
    vals=[a["contributionCount"] for a in d]
    b=tx(25,39,"Contribution activity · last 30 days",23,INK,700)
    b+=tx(936,39,f"{sum(vals):,} contributions",15,"#5EEAD4",700,"end")
    scale=max(max(vals,default=0),1)
    x0,y0,w,h=65,185,860,112
    for f in [0,.5,1]:
        yy=y0-h*f
        b+=f'<path d="M{x0} {yy} H{x0+w}" stroke="{LINE}" stroke-dasharray="4 4"/>'+tx(50,yy+4,round(scale*f,1),11,MUTED,400,"end")
    pts=[(x0+i*w/max(len(vals)-1,1),y0-v/scale*h) for i,v in enumerate(vals)]
    if pts:
        coords=" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)
        b+=f'<polygon points="{x0},{y0} {coords} {pts[-1][0]},{y0}" fill="#60A5FA" opacity=".13"/><polyline points="{coords}" fill="none" stroke="#818CF8" stroke-width="3" stroke-linejoin="round"/>'
        for x,y in pts:
            b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.5" fill="#A5B4FC"/>'
        for i in sorted(set([0,len(d)//3,2*len(d)//3,len(d)-1])):
            b+=tx(pts[i][0],208,d[i]["date"][5:],11,MUTED,400,"middle")
    save_svg("activity.svg",960,230,"Last 30 days of GitHub contributions",b)
    # Isometric blocks, one per calendar day, proportional height
    maximum=max((a["contributionCount"] for a in days),default=1) or 1
    b=tx(25,36,"3D contribution calendar",23,INK,750)+tx(936,36,f"{total:,} contributions",15,"#5EEAD4",700,"end")
    palette=["#202C44","#295D72","#398FA2","#34D399","#8BF2CE"]
    for i,week in enumerate(weeks):
        for a in sorted(week["contributionDays"],key=lambda d:d["date"]):
            day=dt.date.fromisoformat(a["date"]); j=(day.weekday()+1)%7
            n=a["contributionCount"]
            x=22+i*15+j*5; y=122+j*13-i*.38
            ht=0 if n==0 else 5+30*math.sqrt(n/maximum)
            level=0 if n==0 else min(4,max(1,math.ceil(4*n/maximum)))
            col=palette[level]
            b+=f'<g><title>{day.isoformat()}: {n} contributions</title><path d="M{x:.1f} {y-ht:.1f} l10 -4 l5 4 l-10 4 Z" fill="{col}"/>'
            if ht:
                b+=f'<path d="M{x:.1f} {y-ht:.1f} l5 4 v{ht:.1f} l-5 -4 Z" fill="{col}" opacity=".55"/><path d="M{x+5:.1f} {y-ht+4:.1f} l10 -4 v{ht:.1f} l-10 4 Z" fill="{col}" opacity=".78"/>'
            b+="</g>"
    b+=tx(25,229,"One block per day · height represents contribution count",12,MUTED)
    b+=tx(782,229,"Less",11,MUTED)
    for i,c in enumerate(palette): b+=rect(815+i*16,218,12,12,c,2,"none")
    b+=tx(930,229,"More",11,MUTED,400,"end")
    save_svg("contribution-3d.svg",960,250,"Isometric GitHub contribution calendar",b)

def md(s):
    s=str(s).replace("\n"," ").replace("\r"," ")
    return re.sub(r"([\\`*_{\[\]}()#!|<>])",r"\\\1",s)

def replace_section(name,body):
    global readme_text
    start=f"<!-- START:{name} -->"; end=f"<!-- END:{name} -->"
    pattern=re.escape(start)+r"[\s\S]*?"+re.escape(end)
    if not re.search(pattern,readme_text):
        raise ValueError(f"Missing README marker: {name}")
    readme_text=re.sub(pattern,lambda _:start+"\n"+body+"\n"+end,readme_text,count=1)

def update_projects(repos):
    rows=[]
    for r in repos:
        if r.get("fork") or r["name"].casefold()==USER.casefold():
            continue
        name=md(r["name"])
        url="https://github.com/"+urllib.parse.quote(r["full_name"],safe="/")
        rows.append(f"- [**{name}**]({url}) · {md(r.get('language') or 'Other')} · updated {r['pushed_at'][:10]}")
        if len(rows)>=3: break
    replace_section("PROJECTS","\n".join(rows) if rows else "No eligible public repositories yet.")

def update_activity():
    events=github(f"/users/{urllib.parse.quote(USER,safe='')}/events/public?per_page=50")
    labels={"PushEvent":"Pushed commits to","PullRequestEvent":"Updated pull request in","IssuesEvent":"Worked on an issue in","CreateEvent":"Created a ref in","WatchEvent":"Starred","ForkEvent":"Forked","ReleaseEvent":"Published a release in"}
    lines=[]
    for e in events:
        if e["type"] not in labels: continue
        repo=e["repo"]["name"]
        if repo.casefold()==f"{USER}/{USER}".casefold(): continue
        line=f"- {e['created_at'][:10]} · {labels[e['type']]} [**{md(repo)}**](https://github.com/{urllib.parse.quote(repo,safe='/')})"
        if line not in lines: lines.append(line)
        if len(lines)>=3: break
    replace_section("ACTIVITY","\n".join(lines) if lines else "No recent matching public events in the GitHub events feed.")

def update_leetcode():
    query="query($username:String!){recentAcSubmissionList(username:$username,limit:3){title titleSlug timestamp}}"
    r=request("https://leetcode.com/graphql/",payload={"query":query,"variables":{"username":LEET}},extra={"Referer":"https://leetcode.com/"})
    if r.get("errors"): raise ValueError("LeetCode query returned errors")
    rows=r["data"]["recentAcSubmissionList"]
    lines=[]
    for item in rows:
        date=dt.datetime.fromtimestamp(int(item["timestamp"]),dt.timezone.utc).date()
        url="https://leetcode.com/problems/"+urllib.parse.quote(item["titleSlug"],safe="")+"/"
        lines.append(f"- [{md(item['title'])}]({url}) — {date}")
    replace_section("LEETCODE","**Recent accepted submissions (public):**\n\n"+"\n".join(lines) if lines else "No recent public accepted submissions found.")

def update_waka():
    if not WAKA:
        replace_section("WAKA","Connect the WakaTime VS Code extension and configure the repository secret `WAKATIME_TOKEN` to publish weekly coding totals. [WakaTime](https://wakatime.com/)")
        return
    data=request("https://api.wakatime.com/api/v1/users/current/stats/last_7_days",WAKA)["data"]
    if data.get("is_up_to_date") is False: raise ValueError("WakaTime statistics are not up to date")
    rows=[f"**Last 7 days:** {md(data['human_readable_total'])} · daily average {md(data.get('human_readable_daily_average','not reported'))}",""]
    for lang in data.get("languages",[])[:5]:
        p=max(0,min(100,float(lang.get("percent",0))))
        filled=round(p/10)
        rows.append(f"- {md(lang['name'])}: `{'█'*filled}{'░'*(10-filled)}` {p:.1f}% · {md(lang.get('text',''))}")
    replace_section("WAKA","\n".join(rows))

def attempt(label,fn):
    try: fn(); print(f"{label}: OK")
    except Exception as e:
        # Do not include request URLs or credentials in logs.
        print(f"::warning::{label} unavailable ({type(e).__name__}); retaining existing content.")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--initialize",action="store_true",help="Create local static art and honest initial states without network calls")
    args=parser.parse_args()
    static_assets()
    if args.initialize: return
    global readme_text
    readme_text=README.read_text(encoding="utf-8")
    source=ROOT/".arcade-output/pacman-contribution-graph-dark.svg"
    if source.exists():
        def copy_arcade():
            root=ET.parse(source).getroot()
            if not root.tag.endswith("svg"): raise ValueError("Expected SVG image")
            shutil.copyfile(source,ASSETS/"pacman.svg")
        attempt("Pac-Man",copy_arcade)
    else: print("::warning::Pac-Man artifact unavailable; keeping previous image.")
    try:
        user=github("/users/"+urllib.parse.quote(USER,safe=""))
        repos=all_repos()
        attempt("Recent projects",lambda: update_projects(repos))
        try:
            coll=calendar()
        except Exception as e:
            print(f"::warning::Contribution calendar unavailable ({type(e).__name__}); keeping prior contribution charts; overview will show unavailable contribution metrics.")
            coll=None
        # If this is the first refresh, at least show real REST statistics.
        if True:
            attempt("GitHub dashboard",lambda: dashboard(user,repos,coll))
    except Exception as e:
        print(f"::warning::GitHub repository data unavailable ({type(e).__name__}); keeping last successful cards.")
    attempt("GitHub activity",update_activity)
    attempt("LeetCode public submissions",update_leetcode)
    attempt("WakaTime",update_waka)
    if (ROOT/"assets/resume.pdf").is_file():
        replace_section("RESUME", "[![Resume](https://img.shields.io/badge/Resume-Download-13B8A6?style=for-the-badge&logo=readthedocs&logoColor=white)](assets/resume.pdf)")
    else:
        replace_section("RESUME", "[![Resume](https://img.shields.io/badge/Resume-View%20Portfolio-13B8A6?style=for-the-badge&logo=readthedocs&logoColor=white)](https://thejayeshport1.netlify.app/)")
    README.write_text(readme_text,encoding="utf-8")

if __name__=="__main__":
    main()
