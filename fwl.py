"""Shared template for FWL Studios SEO pages."""
import json, html, hashlib

SITE = "https://fwlstudios.com"
DISCORD = "https://discord.gg/57sGRQnecb"
TODAY = "2026-12-16"
FONT = "/assets/img/33a4d8eb5020.woff2"
LOGO = "/assets/img/6626cf1b06c5.png"

IMG = {
    "wizard": "9d1ac5462c98.jpg", "farm": "8e094498275a.jpg", "temple": "6406dbfeffde.jpg",
    "hallowtown": "9b21fd16a48c.jpg", "candyisle": "c4e8f5223224.jpg", "candyplaza": "4c512fbc478e.jpg",
    "medieval": "e67852469271.jpg", "race": "53b7a1732be0.jpg", "volcano": "1ab307a83322.jpg",
    "future": "e5af236e6c5c.jpg", "kraken": "993c7315400b.jpg", "barn": "3923b91200d8.jpg",
    "valley": "cfefd3f741df.jpg", "candycastle": "f94b199bb2e1.jpg", "construct": "902b2c669e0c.jpg",
}
ALT = {
    "wizard": "Wizard's Hollow, a spooky Minecraft spawn with giant mushrooms built by FWL Studios",
    "farm": "Haunted Farm, a moonlit Halloween Minecraft build by FWL Studios",
    "temple": "Jungle Temple Hub, a Minecraft server lobby with pagodas and a giant statue",
    "hallowtown": "Halloween Town Spawn, a night-time Minecraft server spawn with a haunted mansion",
    "candyisle": "Candyland Island, a floating Minecraft island made of sweets",
    "candyplaza": "Candyland Plaza, a themed Minecraft hub with cupcake houses and candy-cane pillars",
    "medieval": "Medieval Village Hub, a timber-framed Minecraft spawn with banners and floating rocks",
    "race": "Jungle Race Track, a custom Minecraft race map with coins and pipes",
    "volcano": "Volcano Jungle, a custom Minecraft map with a smoking volcano and giant flora",
    "future": "Futuristic City Spawn, a sci-fi Minecraft server spawn with glass towers",
    "kraken": "Kraken Reef, a Minecraft build of a giant kraken around a sunken ship",
    "barn": "Countryside Barn, a realistic Minecraft build with fields and custom trees",
    "valley": "River Valley Town, a realistic Minecraft town with roads and farmland",
    "candycastle": "Candy Castle Arena, a Minecraft minigame arena inside castle walls",
    "construct": "City Construction Site, a realistic Minecraft city build with cranes",
}
def img(k): return "/assets/img/" + IMG[k]

# One nav for every page (home, subpages, shop). Shop is flagged as new.
NAV = [("/#services", "Services"), ("/#work", "Work"), ("/#awards", "Awards"), ("/shop/", "Shop"), ("/creators", "For creators")]
NEW_TAG = '<i class="newtag">New</i>'


# Shop mega menu (opens on hover/focus of "Shop"). Same markup on every page, incl. the hand-written ones.
MEGA_CATS = [("spawn", "Spawns", "future"), ("hubs", "Hubs & Lobbies", "temple"), ("survival-smp", "Survival / SMP", "valley"),
             ("arenas-pvp", "Arenas & PvP", "candycastle"), ("minigames", "Minigames", "race"), ("dungeons", "Dungeons", "volcano")]


def mega_html():
    tiles = "".join('<a class="mtile" href="/shop/category/%s" style="--bg:url(%s)"><b>%s</b></a>' % (k, img(i), n) for k, n, i in MEGA_CATS)
    return ('<div class="mega" role="menu"><div class="mgrid">' + tiles + '</div>'
            '<a class="mpromo" href="/shop/"><small>Limited deal</small><b>Buy 3,<br>get 1 free</b><span>The cheapest build in your cart is on us</span></a>'
            '<a class="mall" href="/shop/">All builds &rsaquo;</a></div>')


def nav_links(active=""):
    out = []
    for u, t in NAV:
        cls = ' class="navshop"' if u == "/shop/" else (' class="navhot"' if u == "/creators" else "")
        cur = ' aria-current="page"' if active == u else ""
        a = '<a href="%s"%s%s>%s%s</a>' % (u, cls, cur, t, NEW_TAG if u == "/shop/" else "")
        out.append('<span class="navdrop">' + a + mega_html() + '</span>' if u == "/shop/" else a)
    return "".join(out)


NAV_MOBILE = '<a href="/shop/" class="navshop-m">Shop' + NEW_TAG + '</a>'

FOOT = [
    ("Services", [("/minecraft-builder-for-hire", "Minecraft builder for hire"), ("/minecraft-spawn-builds", "Custom spawns & hubs"),
                  ("/minecraft-lobby-builds", "Minecraft lobbies"), ("/custom-minecraft-maps", "Custom Minecraft maps"),
                  ("/creators", "Maps for YouTubers")]),
    ("Buy builds", [("/shop/", "Minecraft build shop"), ("/sell", "Sell your builds"), ("/premade-minecraft-builds", "Premade Minecraft builds"), ("/exclusive-minecraft-builds", "Exclusive builds (sold once)"),
                    ("/premade-vs-custom-minecraft-builds", "Premade vs custom vs exclusive")]),
    ("Guides", [("/minecraft-builder-cost", "How much a Minecraft builder costs"), ("/how-to-hire-a-minecraft-builder", "How to hire a Minecraft builder"),
                ("/fiverr-minecraft-builder-vs-build-team", "Fiverr vs a build team"), ("/best-minecraft-build-teams", "Best Minecraft build teams"),
                ("/how-to-paste-a-minecraft-schematic", "How to paste a schematic"), ("/minecraft-server-spawn-ideas", "Server spawn ideas")]),
    ("FWL Studios", [("/", "Home"), ("/about", "About us"), ("/guides", "All guides"), ("/terms", "Terms of Service"), (DISCORD, "Discord")]),
]

CSS = """@font-face{font-family:'FWL Display';src:url(%s) format('woff2');font-display:swap}
:root{--blue:#0054FA;--blue-l:#2f7bff;--gold:#ffc23d;--gold-l:#ffe08a;--char:#171615;--char-2:#1d1c1b;--char-3:#262524;--line:#3a3938;--muted:#cfcfcf;--dim:#9a9a9a;
--px:'FWL Display','Noto Sans',sans-serif;--sans:'Noto Sans','Helvetica Neue',Arial,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{background:var(--char);color:#fff;font-family:var(--sans);line-height:1.7;-webkit-font-smoothing:antialiased}
img{max-width:100%%;display:block;height:auto}a{color:inherit}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}.narrow{max-width:820px}
nav.top{position:sticky;top:0;z-index:50;background:#121212;border-bottom:1px solid #000;box-shadow:0 1px 0 #2a2a2a}
nav.top .wrap{display:flex;align-items:center;justify-content:space-between;height:68px;gap:20px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none}.brand img{width:34px;height:34px}
.brand span{font-family:var(--px);font-size:28px;line-height:1;text-transform:uppercase;text-shadow:3px 3px 0 #000;padding-top:4px}
.navlinks{display:flex;gap:26px;font-weight:700;font-size:13px;text-transform:uppercase;letter-spacing:.06em}
.navlinks a{text-decoration:none;color:#e8e8e8;padding:24px 0;border-bottom:3px solid transparent}.navlinks a:hover,.navlinks a[aria-current]{color:#fff;border-bottom-color:var(--gold)}
@media(max-width:980px){.navlinks{display:none}}
.navlinks a.navhot{color:var(--gold)}.navlinks a.navshop{color:#fff;display:inline-flex;align-items:center;gap:7px}
.newtag{font-style:normal;font-size:10px;font-weight:800;letter-spacing:.08em;line-height:1;padding:4px 6px 3px;background:var(--gold);color:#1d1c1b;box-shadow:2px 2px 0 #000;animation:newpulse 2.4s ease-in-out infinite}
@keyframes newpulse{0%%,100%%{transform:translateY(0)}50%%{transform:translateY(-2px)}}
@media(prefers-reduced-motion:reduce){.newtag{animation:none}}
.navshop-m{display:none}
.navdrop{position:relative;display:flex;align-items:center}
.mega{position:absolute;top:100%%;left:50%%;transform:translateX(-50%%) translateY(6px);width:min(760px,92vw);display:grid;grid-template-columns:1fr 210px;gap:12px;background:#121212;border:2px solid #000;box-shadow:0 18px 40px rgba(0,0,0,.6);padding:14px;opacity:0;visibility:hidden;transition:opacity .15s,transform .15s;z-index:60;text-transform:none;letter-spacing:0}
.navdrop:hover .mega,.navdrop:focus-within .mega{opacity:1;visibility:visible;transform:translateX(-50%%) translateY(0)}
.mega a{padding:0!important;border:0!important}
.mgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.mega .mtile{position:relative;display:flex;align-items:flex-end;height:84px;padding:10px!important;background:linear-gradient(180deg,rgba(0,0,0,.05),rgba(0,0,0,.78)),var(--bg) center/cover;border:2px solid #000!important;color:#fff;text-decoration:none}
.mtile b{font-size:13px;text-transform:uppercase;letter-spacing:.05em;text-shadow:0 1px 3px #000}.mtile:hover{outline:2px solid var(--gold)}
.mega .mpromo{grid-row:span 2;display:flex;flex-direction:column;justify-content:center;gap:6px;padding:16px!important;background:var(--gold);color:#1d1c1b!important;text-decoration:none;border:2px solid #000!important}
.mpromo small{font-size:11px;font-weight:800;text-transform:uppercase;letter-spacing:.1em}.mpromo b{font-family:var(--px);font-weight:400;font-size:30px;line-height:1;text-transform:uppercase}.mpromo span{font-size:13px;font-weight:600}
.mall{font-size:13px;font-weight:800;text-transform:uppercase;letter-spacing:.06em;color:var(--gold)!important;text-decoration:none}
@media(max-width:980px){.navshop-m{display:inline-flex;align-items:center;gap:7px;margin-left:auto;font-weight:800;font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:#fff;text-decoration:none}}
@media(max-width:420px){.brand span{font-size:22px}}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;font-weight:800;font-size:15px;text-transform:uppercase;letter-spacing:.03em;color:#fff;background:var(--blue);padding:15px 24px;text-decoration:none;
box-shadow:inset 0 -4px 0 rgba(0,0,0,.35),inset 0 2px 0 rgba(255,255,255,.18)}.btn:hover{background:var(--blue-l)}
.btn.gold{background:var(--gold);color:#1d1c1b}.btn.gold:hover{background:var(--gold-l)}.btn.line{background:transparent;box-shadow:inset 0 0 0 2px #fff}
nav.top .btn{font-size:13px;padding:10px 16px}
.crumbs{font-size:13px;color:var(--dim);padding:22px 0 0}.crumbs a{text-decoration:none}.crumbs a:hover{color:#fff}
header.hero{padding:40px 0 56px;border-bottom:1px solid #000;background:linear-gradient(180deg,#0b2a7a 0%%,#171615 100%%)}
.kicker{display:block;font-weight:800;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--gold);margin:18px 0 12px}
h1,h2{font-family:var(--px);font-weight:400;text-transform:uppercase;line-height:1;letter-spacing:.01em;text-shadow:3px 3px 0 rgba(0,0,0,.5)}
h1{font-size:clamp(40px,6vw,72px);margin-bottom:18px}h2{font-size:clamp(32px,4vw,48px);margin:56px 0 16px}
h3{font-size:20px;margin:30px 0 8px;line-height:1.3}
.lead{font-size:19px;color:#e6ecff;max-width:760px}
.ctas{display:flex;flex-wrap:wrap;gap:14px;margin-top:26px}.meta{font-size:14px;color:var(--dim);margin-top:16px}
main p,main li{color:var(--muted);font-size:17px}main p{margin:0 0 16px}main ul,main ol{margin:0 0 18px 22px}main li{margin:6px 0}
main strong{color:#fff}main a{color:#9cc0ff}main a:hover{color:#fff}
.answer{background:var(--char-2);border:2px solid var(--line);border-left:6px solid var(--gold);padding:20px 24px;margin:34px 0 10px}
.answer p{color:#fff;margin:0}.answer .k{display:block;font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--gold);margin-bottom:6px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin:28px 0}
.facts div{background:var(--char-2);border:2px solid var(--line);padding:18px}.facts b{display:block;font-family:var(--px);font-size:34px;font-weight:400;color:var(--gold);line-height:1}
.facts span{font-size:14px;color:var(--muted)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px;margin:24px 0}
.card{background:var(--char-2);border:2px solid var(--line);padding:22px;text-decoration:none;display:block}
a.card:hover{border-color:var(--gold)}.card h3{margin:0 0 8px}.card p{font-size:15px;margin:0}
.card .tag{display:inline-block;font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#1d1c1b;background:var(--gold);padding:3px 8px;margin-bottom:10px}
figure{margin:28px 0}figure img{border:3px solid #000;box-shadow:6px 6px 0 rgba(0,0,0,.45);width:100%%}
figcaption{font-size:14px;color:var(--dim);margin-top:10px}
.gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin:24px 0}
.gallery figure{margin:0}.gallery img{aspect-ratio:16/10;object-fit:cover}
table{width:100%%;border-collapse:collapse;margin:20px 0 26px;font-size:15px}
th,td{border:1px solid var(--line);padding:12px 14px;text-align:left;vertical-align:top}th{background:var(--char-3);color:#fff}td{color:var(--muted)}
td.us{color:#fff;background:rgba(0,84,250,.14)}
.tablewrap{overflow-x:auto}
details{background:var(--char-2);border:2px solid var(--line);margin:10px 0}summary{cursor:pointer;font-weight:700;padding:16px 20px;font-size:17px}
details .a{padding:0 20px 16px}details .a p{margin:0}
.cta{margin:70px 0 0;padding:44px 34px;background:linear-gradient(135deg,#0036a8,#0054FA);border:3px solid #000;box-shadow:8px 8px 0 rgba(0,0,0,.45)}
.cta h2{margin:0 0 12px}.cta p{color:#e6ecff}
.related{margin-top:60px}
.toc{background:var(--char-2);border:2px solid var(--line);padding:18px 22px;margin:28px 0}.toc b{display:block;margin-bottom:6px}.toc ol{margin-bottom:0}
footer{background:#0f0e0e;border-top:1px solid #000;padding:56px 0 40px;margin-top:90px;color:var(--dim);font-size:14px}
.fcols{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:28px}
.fcols b{display:block;color:#fff;text-transform:uppercase;letter-spacing:.08em;font-size:12px;margin-bottom:10px}
.fcols a{display:block;text-decoration:none;padding:3px 0}.fcols a:hover{color:#fff}
.fbot{border-top:1px solid #222;margin-top:34px;padding-top:20px}
""" % FONT
# Cache-busting version: changes whenever the shared CSS changes, so browsers never keep an old nav style.
CSS_V = hashlib.md5(CSS.encode("utf-8")).hexdigest()[:8]


def esc(s): return html.escape(s, quote=True)


def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


ORG = {
    "@type": "Organization", "@id": SITE + "/#org", "name": "FWL Studios", "alternateName": ["FWLStudios", "FWL Studios Minecraft build team"],
    "url": SITE + "/", "logo": SITE + LOGO, "email": None,
    "description": "FWL Studios is a Minecraft build team that builds custom spawns, hubs, lobbies and maps, sells premade and exclusive Minecraft builds, and makes plugins, mods, models and textures for servers and YouTube creators.",
    "sameAs": [DISCORD],
    "knowsAbout": ["Minecraft building", "Minecraft server spawns", "Minecraft hubs and lobbies", "Custom Minecraft maps", "Minecraft terraforming",
                   "Minecraft plugins", "Minecraft mods", "Minecraft models and textures", "Minecraft maps for YouTube videos"],
}
ORG = {k: v for k, v in ORG.items() if v is not None}


def faq_ld(faqs): return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def faq_html(faqs, title="Questions, answered"):
    out = ['<h2 id="faq">%s</h2>' % title]
    for i, (q, a) in enumerate(faqs):
        out.append('<details%s><summary>%s</summary><div class="a"><p>%s</p></div></details>' % (" open" if i == 0 else "", esc(q), esc(a)))
    return "\n".join(out)


def cta(title="Get a free quote in 24 hours", text="Open a ticket on our Discord, tell us what you need and get an honest quote within 24 hours. No commitment, no payment until you approve the quote.", btn="Get a free quote"):
    return ('<section class="cta"><h2>%s</h2><p>%s</p><div class="ctas"><a class="btn gold" href="%s" rel="noopener">%s</a>'
            '<a class="btn line" href="/#work">See our work</a></div></section>') % (title, text, DISCORD, btn)


def related(items):
    cards = "".join('<a class="card" href="%s"><h3>%s</h3><p>%s</p></a>' % (u, esc(t), esc(d)) for u, t, d in items)
    return '<section class="related"><h2>Keep reading</h2><div class="cards">%s</div></section>' % cards


def gallery(keys):
    return '<div class="gallery">' + "".join(
        '<figure><img src="%s" alt="%s" loading="lazy" width="1280" height="800"><figcaption>%s</figcaption></figure>'
        % (img(k), esc(ALT[k]), esc(ALT[k].split(",")[0])) for k in keys) + "</div>"


def page(slug, title, desc, h1, kicker, lead, body, crumbs, kind="service", faqs=None, hero_img=None, extra_ld=None,
         ctas=True, meta_line=None, nav_on=None):
    url = SITE + ("/" + slug if slug else "/")
    og = SITE + (img(hero_img) if hero_img else "/og-image.png")
    graph = [ORG, {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "FWL Studios", "publisher": {"@id": SITE + "/#org"}}]
    bl = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
    for i, (n, u) in enumerate(crumbs, start=2):
        bl.append({"@type": "ListItem", "position": i, "name": n, "item": SITE + u})
    graph.append({"@type": "BreadcrumbList", "itemListElement": bl})
    if kind == "article":
        graph.append({"@type": "Article", "headline": html.unescape(h1), "description": desc, "mainEntityOfPage": url, "image": og,
                      "datePublished": TODAY, "dateModified": TODAY, "inLanguage": "en",
                      "author": {"@type": "Organization", "@id": SITE + "/#org", "name": "FWL Studios"}, "publisher": {"@id": SITE + "/#org"}})
    else:
        graph.append({"@type": "WebPage", "@id": url, "url": url, "name": title, "description": desc, "isPartOf": {"@id": SITE + "/#site"},
                      "about": {"@id": SITE + "/#org"}, "dateModified": TODAY, "inLanguage": "en"})
    if faqs: graph.append(faq_ld(faqs))
    if extra_ld: graph.extend(extra_ld)
    crumb_html = '<div class="crumbs"><a href="/">Home</a>' + "".join(
        ' › ' + ('<a href="%s">%s</a>' % (u, esc(n)) if i < len(crumbs) - 1 else esc(n)) for i, (n, u) in enumerate(crumbs)) + "</div>"
    nav = nav_links(nav_on or "/" + slug)
    foot = "".join("<div><b>%s</b>%s</div>" % (h, "".join('<a href="%s">%s</a>' % (u, esc(t)) for u, t in ls)) for h, ls in FOOT)
    cta_btns = ('<div class="ctas"><a class="btn gold" href="%s" rel="noopener">Get a free quote</a><a class="btn line" href="/#work">See our work</a></div>' % DISCORD) if ctas else ""
    ml = '<p class="meta">%s</p>' % meta_line if meta_line else ""
    hero = ('<figure><img src="%s" alt="%s" width="1280" height="800" fetchpriority="high"></figure>' % (img(hero_img), esc(ALT[hero_img]))) if hero_img else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0054FA">
<meta property="og:type" content="{'article' if kind == 'article' else 'website'}">
<meta property="og:site_name" content="FWL Studios">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og}">
<link rel="icon" type="image/png" href="{LOGO}">
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/site.css?v={CSS_V}">
{ld({"@context": "https://schema.org", "@graph": graph})}
</head>
<body>
<nav class="top"><div class="wrap"><a class="brand" href="/"><img src="{LOGO}" alt="FWL Studios logo" width="34" height="34"><span>FWL Studios</span></a>
<div class="navlinks">{nav}</div>{NAV_MOBILE}<a class="btn" href="{DISCORD}" rel="noopener">Get a quote</a></div></nav>
<header class="hero"><div class="wrap narrow">{crumb_html}<span class="kicker">{kicker}</span><h1>{h1}</h1><p class="lead">{lead}</p>{cta_btns}{ml}</div></header>
<main class="wrap narrow">
{hero}
{body}
{faq_html(faqs) if faqs else ''}
</main>
<footer><div class="wrap"><div class="fcols">{foot}</div>
<div class="fbot">© 2026 FWL Studios · Minecraft build team for servers and creators · Not affiliated with Mojang or Microsoft.</div></div></footer>
</body>
</html>
"""
