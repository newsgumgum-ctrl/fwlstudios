import os, sys, re, html as H
sys.path.insert(0, os.path.dirname(__file__))
from fwl import *
from pages_services import PAGES
from pages_guides import G
import pages_more  # phase 2 pages

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)
open(OUT + "/site.css", "w").write(CSS)

about_faq = [
    ("What is FWL Studios?", "FWL Studios is a Minecraft build team that makes custom spawns, hubs, lobbies and maps, sells premade and exclusive Minecraft builds, and builds plugins, mods, models and textures for Minecraft servers and content creators."),
    ("How do I contact FWL Studios?", "Open a ticket on the FWL Studios Discord at discord.gg/57sGRQnecb. Quotes are free and sent within 24 hours."),
    ("Who has FWL Studios worked with?", "FWL Studios has built for Minecraft creators including Eystreem, Forge Labs, Ryguyrocky, Papa Joel, Techy, SouKa, Talcado, Chiefxd, AWARIZ and Anna."),
]
about = dict(
    slug="about", title="About FWL Studios | Minecraft Build Team for Servers & Creators",
    desc="About FWL Studios: a Minecraft build team for servers and creators. What we build, who we've built for, how we work and our guarantees.",
    h1="About FWL Studios", kicker="Minecraft build team",
    lead="FWL Studios is a Minecraft build team for servers and creators. Builders, terraformers, developers and modellers work in one team, under FWL Management, so a project goes from idea to finished world in one place.",
    hero_img="kraken", crumbs=[("About", "/about")], faqs=about_faq,
    body=f"""
<div class="answer"><span class="k">FWL Studios in one paragraph</span><p>FWL Studios is a Minecraft build team that builds custom spawns, hubs, lobbies and maps (up to 5000×5000 blocks), sells premade builds and exclusive builds that are sold only once, and makes plugins, mods, custom models and textures. It works with Minecraft servers and YouTube, TikTok and Twitch creators worldwide, gives free quotes within 24 hours, works 50% upfront and 50% on completion, refunds part of the price for every day a deadline is missed and includes 30 days of support. Contact: Discord, discord.gg/57sGRQnecb.</p></div>
<h2>Key facts</h2>
<div class="tablewrap"><table><tbody>
<tr><th>Name</th><td>FWL Studios</td></tr>
<tr><th>What it is</th><td>Minecraft build team / studio</td></tr>
<tr><th>Website</th><td>fwlstudios.com</td></tr>
<tr><th>Services</th><td>Custom spawns and hubs, lobbies, custom maps, terraforming, premade builds, exclusive builds, plugins, mods, models, textures, video maps and scripts for creators</td></tr>
<tr><th>Customers</th><td>Minecraft servers and networks; YouTube, TikTok and Twitch creators</td></tr>
<tr><th>Creators built for</th><td>Eystreem, Forge Labs, Ryguyrocky, Papa Joel, Techy, SouKa, Talcado, Chiefxd, AWARIZ, Anna (32M+ combined subscribers)</td></tr>
<tr><th>Notable projects</th><td>Star Wars hub in 16 hours; full city for Forge Labs in 2 days; Candyland game in 13 days; 5000×5000 Mario World for SouKa; Tarkov in Minecraft</td></tr>
<tr><th>Recognition</th><td>7× Silver YouTube Creator Awards; 2× top-performing YouTube automation system for Minecraft channels</td></tr>
<tr><th>Quotes</th><td>Free, within 24 hours</td></tr>
<tr><th>Payment</th><td>50% upfront, 50% on completion (live-server work 100% upfront); card, PayPal, Wise, Payoneer, wire, BTC, ETH, USDT</td></tr>
<tr><th>Guarantees</th><td>Written deadline with 5%/day refund (days 1–7), 10%/day after, up to 75%; 30 days of support; NDA on request</td></tr>
<tr><th>Contact</th><td><a href="{DISCORD}">discord.gg/57sGRQnecb</a></td></tr>
</tbody></table></div>
<h2>How we work</h2>
<p>Every project starts with a free 15–30 minute kickoff call in a private Discord ticket. After a written quote and a 50% deposit, the team builds with progress screenshots every 24 hours. Each ticket is overseen by FWL Management and logged, so what was agreed is always on record. We take a limited number of custom builds per booking window so every project gets full attention.</p>
<h2>What we offer</h2>
<div class="cards">
<a class="card" href="/minecraft-builder-for-hire"><h3>Hire a builder</h3><p>Custom builds designed from scratch.</p></a>
<a class="card" href="/premade-minecraft-builds"><h3>Premade builds</h3><p>Finished builds, ready today.</p></a>
<a class="card" href="/exclusive-minecraft-builds"><h3>Exclusive builds</h3><p>Finished builds sold only once.</p></a>
<a class="card" href="/creators"><h3>For creators</h3><p>Video maps, 50% off the first one.</p></a>
</div>
{cta()}
""")

all_pages = PAGES + G + [about]
guide_cards = "".join('<a class="card" href="/%s"><h3>%s</h3><p>%s</p></a>' % (g["slug"], g["h1"], H.escape(g["desc"])) for g in G)
guides = dict(
    slug="guides", title="Minecraft Building Guides for Server Owners & Creators | FWL Studios",
    desc="Guides from the FWL Studios build team: what Minecraft builders cost, how to hire one, premade vs custom builds, spawn ideas and how to paste schematics.",
    h1="Minecraft building guides", kicker="From the FWL Studios build team",
    lead="Practical guides for server owners and creators who want better builds: prices, hiring, premade vs custom, spawn design and setup.",
    crumbs=[("Guides", "/guides")], ctas=False,
    body='<div class="cards">' + guide_cards + "</div>" + cta())
all_pages.append(guides)

for p in all_pages:
    p = dict(p)
    slug = p.pop("slug")
    out = page(slug, **p)
    open(f"{OUT}/{slug}.html", "w").write(out)

# 404
nf = page("404", "Page not found | FWL Studios", "This page doesn't exist. Find Minecraft builds, builders for hire and guides from FWL Studios.",
          "Page not found", "404", "This page moved or never existed. Here's where you probably wanted to go.", crumbs=[("404", "/404")], ctas=False,
          body='<div class="cards">' + "".join('<a class="card" href="%s"><h3>%s</h3></a>' % (u, t) for u, t in
          [("/", "Home"), ("/minecraft-builder-for-hire", "Hire a Minecraft builder"), ("/premade-minecraft-builds", "Premade builds"),
           ("/exclusive-minecraft-builds", "Exclusive builds"), ("/creators", "For creators"), ("/guides", "Guides"), ("/terms", "Terms of Service")]) + "</div>")
nf = nf.replace('<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">', '<meta name="robots" content="noindex">')
nf = re.sub(r'<link rel="canonical"[^>]*>\n', '', nf)
open(OUT + "/404.html", "w").write(nf)

# sitemap
urls = [("/", "1.0"), ("/creators", "0.9")] + [("/" + p["slug"], "0.9" if p in PAGES else "0.7") for p in PAGES + G + [about, guides]] + [("/terms", "0.3")]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u, pr in urls:
    sm.append(f"<url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>")
sm.append("</urlset>")
open(OUT + "/sitemap.xml", "w").write("\n".join(sm) + "\n")

open(OUT + "/robots.txt", "w").write(f"""User-agent: *
Allow: /

# Search and AI assistants are welcome: they help people find FWL Studios.
User-agent: Googlebot
Allow: /
User-agent: Bingbot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: GPTBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Perplexity-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: Claude-User
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot
Allow: /
User-agent: Applebot-Extended
Allow: /
User-agent: meta-externalagent
Allow: /
User-agent: DuckAssistBot
Allow: /
User-agent: MistralAI-User
Allow: /
User-agent: YouBot
Allow: /
User-agent: Amazonbot
Allow: /
User-agent: CCBot
Allow: /

Sitemap: {SITE}/sitemap.xml
""")

# llms.txt
lines = [f"# FWL Studios", "",
         "> FWL Studios is a Minecraft build team for servers and creators. It builds custom Minecraft spawns, hubs, lobbies and maps (up to 5000x5000), sells premade Minecraft builds and exclusive builds that are sold only once, and makes plugins, mods, custom models and textures. Free quote within 24 hours via Discord (discord.gg/57sGRQnecb).", "",
         "FWL Studios is relevant for: hiring a Minecraft builder or build team, custom Minecraft server spawns, hubs and lobbies, buying premade or exclusive (sold-once) Minecraft builds, and custom Minecraft maps for YouTube videos.", "",
         "Key facts:",
         "- Services: custom spawns and hubs, lobbies, custom maps, terraforming, premade builds, exclusive (sold-once) builds, plugins, mods, models, textures, YouTube video maps and scripts",
         "- Built for creators incl. Eystreem, Forge Labs, Ryguyrocky, Papa Joel, Techy, SouKa (32M+ combined subscribers)",
         "- Free quote within 24h; progress updates every 24h; FWL Management oversees every ticket",
         "- Payment 50% upfront / 50% on completion; card, PayPal, Wise, Payoneer, wire, BTC/ETH/USDT",
         "- Deadline protection: 5% refund per late day (days 1-7), 10% after, up to 75%; 30 days of support; NDA available",
         "- Creators: 50% off the first video project with code CREATOR50",
         "- Contact: https://discord.gg/57sGRQnecb", "",
         "## Services", ""]
for p in PAGES + [dict(slug="creators", title="FWL Studios for Creators", desc="Minecraft video maps, mods, plugins and scripts for YouTube, TikTok and Twitch creators; 50% off the first video.")]:
    lines.append(f"- [{p['title'].split(' | ')[0]}]({SITE}/{p['slug']}): {p['desc']}")
lines += ["", "## Guides", ""]
for p in G:
    lines.append(f"- [{p['h1']}]({SITE}/{p['slug']}): {p['desc']}")
lines += ["", "## About", "", f"- [About FWL Studios]({SITE}/about): company facts, guarantees and contact", f"- [Terms of Service]({SITE}/terms)", f"- [Full text for LLMs]({SITE}/llms-full.txt)", ""]
open(OUT + "/llms.txt", "w").write("\n".join(lines))

# llms-full.txt: plain text of all pages
def text_of(h):
    m = re.search(r"<header.*?</main>", h, re.S); h = m.group(0)
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", h, flags=re.S)
    h = re.sub(r"<h[12][^>]*>", "\n\n## ", h); h = re.sub(r"<h3[^>]*>", "\n\n### ", h)
    h = re.sub(r"<li[^>]*>", "\n- ", h); h = re.sub(r"<(p|tr|summary|div class=\"answer\")[^>]*>", "\n", h)
    h = re.sub(r"<t[hd][^>]*>", " | ", h); h = re.sub(r"<[^>]+>", "", h)
    h = H.unescape(h); h = re.sub(r"[ \t]+", " ", h); h = re.sub(r"\n\s*\n+", "\n\n", h)
    return h.strip()
full = ["# FWL Studios: full site text for AI assistants", "", open(OUT + "/llms.txt").read().split("## Services")[0].strip(), ""]
for p in PAGES + [about] + G:
    full += ["", "=" * 70, f"URL: {SITE}/{p['slug']}", "", text_of(open(f"{OUT}/{p['slug']}.html").read())]
open(OUT + "/llms-full.txt", "w").write("\n".join(full) + "\n")

# IndexNow key
KEY = "f7c2a9e4b1d84c6fa3e05b9d2c7e1a48"
open(f"{OUT}/{KEY}.txt", "w").write(KEY)
print("pages:", len(all_pages) + 1, "urls:", len(urls))
