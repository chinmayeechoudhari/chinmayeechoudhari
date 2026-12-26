"""Draw an animated sage contribution heatmap from real GitHub data."""
import json, os, urllib.request

QUERY = """query($login:String!){user(login:$login){contributionsCollection{
totalCommitContributions contributionCalendar{totalContributions
weeks{contributionDays{date weekday contributionCount contributionLevel}}}}}}"""
FILL = {"NONE": "#E9ECE0", "FIRST_QUARTILE": "#C9D3BC", "SECOND_QUARTILE": "#9CAF88",
        "THIRD_QUARTILE": "#6F8763", "FOURTH_QUARTILE": "#34432F"}

def fetch(login, token):
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", body,
                                 {"Authorization": f"bearer {token}"})
    with urllib.request.urlopen(req, timeout=30) as res:
        data = json.load(res)
    if "errors" in data:
        raise SystemExit(data["errors"])
    return data["data"]["user"]["contributionsCollection"]

def draw(col):
    cal = col["contributionCalendar"]
    weeks = cal["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    best = run = 0
    for d in days:
        run = run + 1 if d["contributionCount"] else 0
        best = max(best, run)
    active = sum(1 for d in days if d["contributionCount"])
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 230" role="img" '
           f'aria-label="{cal["totalContributions"]} contributions in the last year">',
           '<style>text{font:14px Georgia,serif;fill:#5E7356}.b{font-size:22px;font-weight:bold;fill:#34432F}'
           '.c{opacity:0;transform-box:fill-box;transform-origin:center;animation:pop .5s ease-out forwards}'
           '@keyframes pop{from{opacity:0;transform:scale(.2)}to{opacity:1;transform:scale(1)}}'
           '@media (prefers-reduced-motion:reduce){.c{animation:none;opacity:1}}</style>',
           '<rect width="900" height="230" rx="20" fill="#F8F6EC"/>',
           '<text class="b" x="32" y="42">my year in green</text>']
    for i, week in enumerate(weeks):
        for d in week["contributionDays"]:
            y = d["weekday"]
            out.append(f'<rect class="c" style="animation-delay:{i * .035 + y * .02:.2f}s" '
                       f'x="{32 + i * 15.8:.1f}" y="{62 + y * 16}" width="12" height="12" rx="3" '
                       f'fill="{FILL[d["contributionLevel"]]}"><title>{d["date"]}: {d["contributionCount"]}</title></rect>')
    out.append(f'<text x="32" y="205">{cal["totalContributions"]} contributions · '
               f'{col["totalCommitContributions"]} commits · {active} active days · '
               f'longest streak {best} days</text></svg>')
    return "".join(out)

if __name__ == "__main__":
    svg = draw(fetch(os.environ["GH_LOGIN"], os.environ["GH_TOKEN"]))
    with open("assets/heatmap.svg", "w", encoding="utf-8") as f:
        f.write(svg)
