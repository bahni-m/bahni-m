"""Proposed README.md for direction A and B, built from the live README text (no copy changes except layout).
Writes out/README-A.md, out/README-B.md (asset paths as they'd be in the repo: assets/...)."""
import pathlib, re
H = pathlib.Path(__file__).parent
src = (H.parent / "prof" / "README.md").read_text()
UTM = "?utm_source=github&utm_medium=readme&utm_campaign=sapa&utm_content=hire"

def pic(name, alt, width=None, link=None):
    w = f' width="{width}"' if width else ' width="100%"'
    tag = f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.{ext(name)}"><img src="assets/{name}-light.{ext(name)}" alt="{alt}"{w}></picture>'
    return f'<a href="{link}">{tag}</a>' if link else tag
def ext(n): return "gif" if n.startswith("hero") else "png"

def section(start, end):
    i = src.index(start); j = src.index(end, i) if end else len(src)
    return src[i:j].strip()

bio = section("**Building a business with agents.**", "### / hire me")
hire_p = section("I set up the agent with you", "| Agent |")
hire_t = section("| Agent |", "**[Book a 15-min fit call]")
founders = section("<table>", "[Threads]")
social = section("[Threads](https", "### / open tools")
tools_t = section("| Repo |", "### / stack")
before_p = section("Before agents, I led", "<p align")
foot = section("<sub>Images are rendered", None)

def build(d):
    cta = (f'<p>{pic(f"cta{d}-book","Book a 15-min fit call",width=260 if d=="A" else 250,link="https://cal.com/bahni-m/15min")} '
           f'{pic(f"cta{d}-pricing","Pricing",width=110 if d=="A" else 100,link="https://sapa.agency/pricing/"+UTM)} '
           f'{pic(f"cta{d}-work","Setups so far",width=150 if d=="A" else 140,link="https://sapa.agency/work/"+UTM)}</p>')
    hero_alt = ("I build AI agents that bring in customers. One agent, one job: find, reply, you approve, booked." if d == "A"
                else "AI agents that bring in customers, done for you. One agent, one job; a person on your team approves what matters.")
    return "\n\n".join([
        f'<p align="center">\n  {pic("hero", hero_alt, link="https://sapa.agency/?utm_source=github&utm_medium=readme&utm_campaign=sapa&utm_content=hero")}\n</p>',
        bio,
        cta,
        pic(f"h{d}-hire", "hire me: one AI agent for one customer-acquisition job"),
        hire_p, hire_t,
        pic(f"h{d}-building", "building"),
        founders, social,
        pic(f"h{d}-tools", "open tools for agent users"),
        tools_t,
        f'<p align="center">\n  {pic("stack", "Claude Code, Cloudflare Workers and D1, Nuxt, Vue, TypeScript, Python, Playwright, git and cron")}\n</p>',
        before_p,
        f'<p align="center">\n  {pic("stats", "15+ MVPs in 12 months, 1M+ contents tagged, 90% less account hijacking, AI products since 2019")}\n</p>',
        foot,
    ]) + "\n"

for d in "AB":
    md = build(d).replace("assets/hero-", f"assets/hero{d}-").replace("assets/stack-", f"assets/stack{d}-").replace("assets/stats-", f"assets/stats{d}-")
    (H / "out" / f"README-{d}.md").write_text(md)
print("ok")
