"""FWL Studios Shop — static page generator (runs in GitHub Actions after _build_pages.py).

Builds SEO pages from the live Supabase catalogue:
  /shop, /shop/<slug>, /shop/category/<c>, /shop/theme/<t>, /shop/version/<v>
plus the app pages (/cart, /account, /purchases, /sell, /admin, /build) and adds
the shop to sitemap.xml and llms.txt. Works (with an empty catalogue) before Supabase is set up.
"""
import os, re, sys, json, html, urllib.request, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fwl import SITE, DISCORD, LOGO, NAV, NAV_MOBILE, nav_links, FOOT, ORG, TODAY, esc, img

OUT = sys.argv[1] if len(sys.argv) > 1 else "."


def ld(obj):
    # JSON-LD with <, >, & escaped so user text can never close the script tag
    j = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    bs = chr(92)  # backslash
    j = j.replace("<", bs + "u003c").replace(">", bs + "u003e").replace("&", bs + "u0026")
    return '<script type="application/ld+json">' + j + "</script>"
# Cache-busting version from the actual file contents (site CSS + shop assets), not a fixed date.
import hashlib as _hl
from fwl import CSS as _SITE_CSS
_h = _hl.md5(_SITE_CSS.encode("utf-8"))
for _f in ("shop.css", "shop.js", "shop-config.js"):
    _fp = os.path.join(os.path.dirname(os.path.abspath(__file__)), _f)
    if os.path.exists(_fp):
        _h.update(open(_fp, "rb").read())
VER = _h.hexdigest()[:8]

CATS = {
    "spawn": ("Spawns", "Spawn", "Premade Minecraft Spawns for Sale",
              "Server spawns players remember: a stunning centrepiece, clear paths to every game mode and smooth performance. Every spawn here is ready to paste with WorldEdit or FAWE, and most can be customised with your server name and colours. Choose a premade spawn for the lowest price, or an exclusive spawn that is sold to one server only."),
    "hubs": ("Hubs & Lobbies", "Hub", "Minecraft Hubs & Lobbies for Sale",
             "Hubs and lobbies for networks and minigame servers, laid out so players find every game in seconds. Spots for NPC selectors, portals, holograms and leaderboards are planned in, and every build is optimised to load fast for new players."),
    "survival-smp": ("Survival / SMP", "SMP Spawn", "Minecraft SMP & Survival Spawns for Sale",
                     "Spawns for SMP and survival servers with shops, crates, rules boards and an exit to the wild nobody can miss. Download today, paste in minutes and open your server with a spawn that makes new players stay."),
    "skyblock": ("SkyBlock", "SkyBlock Spawn", "Minecraft SkyBlock Spawns & Islands for Sale",
                 "Floating SkyBlock spawns, starter islands and warp areas designed to look good from every angle in the void. Ready-to-paste schematics for SkyBlock and OneBlock servers."),
    "prison": ("Prison", "Prison Build", "Minecraft Prison Mines & Spawns for Sale",
               "Prison spawns, rank mines and cell blocks laid out so players always know where the next rank is. Mine packs are sized for smooth resets and fair competition."),
    "factions": ("Factions", "Factions Spawn", "Minecraft Factions Spawns & Warzones for Sale",
                 "Factions and lifesteal spawns with safe zones, warzones and outposts built for combat: clear borders, good cover and sightlines that make fights fun."),
    "arenas-pvp": ("Arenas & PvP", "PvP Arena", "Minecraft PvP Arenas for Sale",
                   "PvP, KitPvP, BoxPvP and duel arenas with balanced cover and themed decoration. Arena packs give you several maps at once for practice and minigame servers."),
    "minigames": ("BedWars & Minigames", "Minigame Map", "Minecraft BedWars & Minigame Maps for Sale",
                  "BedWars, SkyWars, KOTH, Hide & Seek and other minigame maps, sold one by one or in packs. Balanced islands and lanes, clear team colours and ready-to-paste schematics for minigame networks."),
    "dungeons": ("Dungeons & Boss Arenas", "Dungeon", "Minecraft Dungeons & Boss Arenas for Sale",
                 "Dungeons, boss rooms and boss arenas for RPG, MMO and survival servers, built for MythicMobs-style fights with clear entrances, arenas and loot rooms."),
    "rpg": ("RPG", "RPG Build", "Minecraft RPG Maps & Towns for Sale",
            "RPG towns, dungeons and quest hubs for roleplay and MMO servers, with details that make players explore."),
    "exploration": ("Exploration", "Exploration Map", "Minecraft Exploration Maps for Sale",
                    "Big worlds made to explore: custom terrain, hidden secrets and landmarks for survival servers, adventure maps and videos."),
    "floating-islands": ("Floating Islands", "Floating Island", "Minecraft Floating Island Builds for Sale",
                         "Floating islands for spawns, lobbies and skyblock servers, with custom organics, waterfalls and terrain underneath."),
    "assets": ("Asset Packs", "Asset Pack", "Minecraft Asset Packs & Build Packs for Sale",
               "Asset packs for builders: hundreds of ready-made trees, rocks, ruins, stalls, statues, interiors and seasonal props you paste with WorldEdit or FAWE to finish spawns and maps in hours instead of days."),
    "bundles": ("Bundles", "Bundle", "Minecraft Build Bundles",
                "Several builds in one package at a discounted price. Perfect for server owners who want diverse environments, from spawns to minigame maps, in one purchase."),
    "free": ("Free Maps", "Free Map", "Free Minecraft Spawns & Maps",
             "Free Minecraft builds from FWL Studios and our builders. Create a free account and download them instantly."),
}
THEMES = {"medieval": "Medieval", "fantasy": "Fantasy / Magic", "nature": "Nature", "sci-fi": "Sci-Fi / Space", "candy": "Candy / Sweet",
          "halloween": "Halloween", "christmas": "Snow / Christmas", "underwater": "Underwater", "oriental": "Oriental", "nether": "Nether",
          "end": "End", "greek-roman": "Greek / Roman", "wild-west": "Wild West", "modern": "Modern / City", "tropical": "Tropical / Island", "pirate": "Pirate", "multi": "Multi Theme"}
VERSIONS = {"1.8": "Java 1.8+", "1.12": "Java 1.12+", "1.16": "Java 1.16+", "1.19": "Java 1.19+", "1.20": "Java 1.20+", "1.21": "Java 1.21+", "bedrock": "Bedrock"}

SHOP_FAQ = [
    ("How do I download a build after buying?", "Right after PayPal confirms your payment the build appears in your purchases with a download button, and you get an email with a link. Downloads are available any time from your account."),
    ("How do I install a premade Minecraft build?", "Upload the schematic to your WorldEdit or FastAsyncWorldEdit schematics folder, stand where you want it and run //schem load followed by //paste -a. Our guide explains every step, and our team can paste it on your server for you."),
    ("What is an exclusive build?", "An exclusive build is sold only once. After you buy it, it is removed from the shop so no other server can have it."),
    ("Which Minecraft versions are supported?", "Each build lists its compatible versions, from Java 1.8+ to 1.21+, and some builds support Bedrock."),
    ("Can I sell my own builds here?", "Yes. Create a free freelancer account, submit your build and our team reviews it. Approved builds go live in the shop and you earn from every sale."),
    ("How do I pay?", "Checkout is handled by PayPal, so you can pay with your PayPal balance or a debit or credit card."),
]


# ------------------------------------------------------------------ data
def load_config():
    p = os.path.join(OUT, "shop-config.js")
    if not os.path.exists(p):
        return {}
    s = open(p, encoding="utf-8").read()
    g = lambda k: (re.search(k + r'\s*:\s*"([^"]*)"', s) or [None, ""])[1]
    return {"url": g("supabaseUrl").rstrip("/"), "key": g("supabaseAnonKey")}


def load_builds(cfg):
    fx = os.environ.get("FWL_SHOP_FIXTURE")
    if fx:
        return json.load(open(fx))
    if not cfg.get("url") or not cfg.get("key"):
        print("shop: Supabase not configured yet, building empty shop")
        return []
    cols = "id,slug,title,short_desc,description,price,compare_price,category,themes,versions,size,images,exclusive,status,featured,sales_count,seller_name,created_at,updated_at"
    url = f"{cfg['url']}/rest/v1/builds?select={cols}&status=eq.approved&order=created_at.desc&limit=1000"
    req = urllib.request.Request(url, headers={"apikey": cfg["key"], "Authorization": "Bearer " + cfg["key"]})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.loads(r.read().decode())
        print("shop: loaded", len(data), "builds")
        return [b for b in data if re.fullmatch(r"[a-z0-9-]{3,80}", b.get("slug") or "")]
    except Exception as e:
        # Fail the deploy so the previous version (with all product pages) stays online.
        print("shop: could not load builds:", e)
        sys.exit(1)


# ------------------------------------------------------------------ html helpers
def money(n):
    n = float(n)
    return "FREE" if n == 0 else "$%.2f" % n


# Size buckets used by the filters (same rules as size_bucket() in shop.js)
SIZES = {"small": "Small", "medium": "Medium", "big": "Big", "huge": "Huge", "pack": "Pack"}


ALL_BUILDS = []


def size_bucket(sz):
    s = (sz or "").lower()
    nums = [int(n) for n in re.findall(r"\d+", s)]
    if re.search(r"pack|maps|arenas|mines|assets|koths|islands", s):
        return "pack"
    if len(nums) >= 2:
        m = max(nums[:2])
        return "small" if m <= 200 else "medium" if m <= 450 else "big" if m <= 900 else "huge"
    return ""


# Deal shown everywhere in the shop: every 3 paid builds in the cart, the cheapest one is free.
DEAL_TEXT = "Buy 3 builds, get the cheapest free"
CAT_IMG = {"spawn": "future", "hubs": "temple", "survival-smp": "valley", "skyblock": "candyisle", "prison": "construct",
           "factions": "medieval", "arenas-pvp": "candycastle", "minigames": "race", "dungeons": "volcano", "rpg": "wizard",
           "exploration": "kraken", "floating-islands": "candyisle", "assets": "barn", "bundles": "candyplaza", "free": "farm"}
TILE_CATS = ["spawn", "hubs", "survival-smp", "skyblock", "prison", "arenas-pvp", "minigames", "dungeons", "bundles"]
POPULAR = ["Spawn", "Lobby", "Medieval", "Halloween", "Boss", "PvP"]
ANNOUNCE_ITEMS = [f"{DEAL_TEXT} · no code needed", "Instant download after checkout", "Exclusive builds are sold only once",
                  "Custom build? Free quote in 24h"]
ANNOUNCE = ('<div class="announce" aria-label="Shop offers"><div class="atrack">' +
            "".join(f"<span>{esc(t)}</span>" for t in ANNOUNCE_ITEMS * 4) + "</div></div>")


def nav_html(active=""):
    items = nav_links(active)
    return f"""<nav class="top"><div class="wrap"><a class="brand" href="/"><img src="{LOGO}" alt="FWL Studios logo" width="34" height="34"><span>FWL Studios</span></a>
<div class="navlinks">{items}</div>{NAV_MOBILE}<div class="navshop"><a class="navcart" href="/cart" aria-label="Cart">Cart<span class="cart-count" hidden>0</span></a><span id="nav-account"><a href="/account" class="navacct">Log in</a></span><a class="btn" href="{DISCORD}" rel="noopener">Get a quote</a></div></div></nav>"""


def foot_html():
    cols = "".join("<div><b>%s</b>%s</div>" % (h, "".join('<a href="%s">%s</a>' % (u, esc(t)) for u, t in ls)) for h, ls in FOOT)
    return f"""<footer><div class="wrap"><div class="fcols">{cols}</div>
<div class="fbot">© 2026 FWL Studios · Minecraft build team and build shop · Not affiliated with Mojang or Microsoft.</div></div></footer>"""


def doc(path, title, desc, body, page, graph=None, index=True, og=None, active="/shop/", extra_head=""):
    url = SITE + path
    og = og or SITE + img("medieval")
    g = [ORG, {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "FWL Studios", "publisher": {"@id": SITE + "/#org"}}] + (graph or [])
    robots = "index, follow, max-image-preview:large, max-snippet:-1" if index else "noindex, follow"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
{'<link rel="canonical" href="' + url + '">' if index else ''}
<meta name="theme-color" content="#0054FA">
<meta property="og:type" content="{'product' if page == 'product' else 'website'}">
<meta property="og:site_name" content="FWL Studios">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{esc(og)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{esc(og)}">
<link rel="icon" type="image/png" href="{LOGO}">
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/site.css?v={VER}"><link rel="stylesheet" href="/shop.css?v={VER}">
{extra_head}
{ld({"@context": "https://schema.org", "@graph": g})}
</head>
<body data-page="{page}">
{ANNOUNCE}
{nav_html(active)}
{body}
{foot_html()}
<script src="/shop-config.js?v={VER}"></script>
<script type="module" src="/shop.js?v={VER}"></script>
</body>
</html>
"""


def crumbs(items):
    h = '<div class="crumbs"><a href="/">Home</a>' + "".join(
        " › " + ('<a href="%s">%s</a>' % (u, esc(n)) if i < len(items) - 1 else esc(n)) for i, (n, u) in enumerate(items)) + "</div>"
    j = {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}] +
         [{"@type": "ListItem", "position": i + 2, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}
    return h, j


def card(b):
    """Product card. Keep the markup identical to card() in shop.js."""
    im = (b.get("images") or [None])[0] or img("future")
    price = float(b["price"]); cp = float(b.get("compare_price") or 0)
    sale = cp > price
    cat_name, cat_single = CATS.get(b["category"], ("Build", "Build"))[:2]
    sb = size_bucket(b.get("size"))
    tags = f'<span class="ptag">{esc(cat_single)}</span>' + (f'<span class="ptag">{esc(SIZES[sb])}</span>' if sb else "")
    flags = (f'<span class="poff">-{round((1 - price / cp) * 100)}%</span>' if sale else "") + \
            ('<span class="pexcl">Exclusive</span>' if b.get("exclusive") else "") + ('<span class="pfree">Free</span>' if price == 0 else "")
    return f"""<article class="pcard" data-id="{esc(b['id'])}"><a href="/shop/{esc(b['slug'])}" class="pimg"><img src="{esc(im)}" alt="{esc(b['title'])} – premade Minecraft {esc(cat_single.lower())} by {esc(b.get('seller_name') or 'FWL Studios')}" loading="lazy" width="640" height="400"><span class="ptags">{tags}</span><span class="pflags">{flags}</span></a>
<div class="pmeta"><h3><a href="/shop/{esc(b['slug'])}">{esc(b['title'])}</a></h3><p class="pdesc">{esc(b.get('short_desc') or '')}</p>
<div class="prow"><span class="price">{('<s>' + money(cp) + '</s> ') if sale else ''}{money(price)}</span><button class="btn mini add-cart" data-id="{esc(b['id'])}" data-price="{esc(str(b['price']))}">{'Get free' if price == 0 else 'Add to cart'}</button></div></div></article>"""


def _count(builds, key, k):
    if key == "category": return sum(1 for b in builds if b.get("category") == k)
    if key == "size": return sum(1 for b in builds if size_bucket(b.get("size")) == k)
    return sum(1 for b in builds if k in (b.get(key) or []))


def flist(kind, key, mapping, active, base, builds, collapse=False):
    rows = "".join(
        f'<a class="fopt{" on" if k == active else ""}" data-f="{kind}" data-v="{esc(k)}"'
        + (f' href="/shop/{base}/{esc(k)}"' if base else ' href="#"')
        + f'><span class="box"></span><span class="fl">{esc(v if isinstance(v, str) else v[0])}</span><span class="fc">{_count(builds, key, k)}</span></a>'
        for k, v in mapping.items())
    search = f'<input class="fsearch" type="search" placeholder="Search {kind}s…" aria-label="Search {kind}s">' if collapse else ""
    more = '<button type="button" class="link fmore">Show all</button>' if collapse else ""
    return f'{search}<div class="flist{" short" if collapse else ""}">{rows}</div>{more}'


def filters(builds, cat="", theme="", ver=""):
    builds = ALL_BUILDS or builds
    size_chips = "".join(f'<button type="button" class="chip" data-f="size" data-v="{k}">{v}</button>' for k, v in SIZES.items())
    quick = "".join(f'<button type="button" class="chip" data-f="quick" data-v="{k}">{v}</button>'
                    for k, v in [("new", "New arrivals"), ("sale", "On sale"), ("exclusive", "Exclusive"), ("free", "Free")])
    return f"""<aside class="filters" id="shop-filters" aria-label="Filters"><div class="fhead"><b>Filters</b><button type="button" class="link" id="f-clear">Clear all</button></div>
<div class="fgroup"><h3>Quick filters</h3><div class="chips">{quick}</div></div>
<div class="fgroup"><h3>Size</h3><div class="chips">{size_chips}</div></div>
<div class="fgroup"><h3>Category</h3>{flist("category", "category", CATS, cat, "category", builds)}</div>
<div class="fgroup"><h3>Theme</h3>{flist("theme", "themes", THEMES, theme, "theme", builds, collapse=True)}</div>
<div class="fgroup"><h3>Version</h3>{flist("version", "versions", VERSIONS, ver, "version", builds)}</div></aside>"""


def tiles(builds):
    out = []
    for k in TILE_CATS:
        name = CATS[k][0]; n = _count(builds, "category", k)
        first = next((b for b in builds if b.get("category") == k and b.get("images")), None)
        bg = first["images"][0] if first else img(CAT_IMG[k])
        out.append(f'<a class="ctile" href="/shop/category/{k}" data-f="category" data-v="{k}" style="--bg:url({esc(bg)})"><b>{esc(name)}</b><span>{n} build{"s" if n != 1 else ""}</span></a>')
    return '<div class="ctiles">' + "".join(out) + "</div>"


def search_box():
    tags = "".join(f'<button type="button" class="ptag-btn" data-q="{esc(t)}">{esc(t)}</button>' for t in POPULAR)
    return f"""<div class="hsearch"><input id="shop-search" type="search" placeholder="Search builds, themes, sizes…" aria-label="Search builds" autocomplete="off">
<div class="popular"><span>Popular:</span>{tags}</div></div>"""


def faq_block(faqs):
    h = '<section class="shopsec seo-copy"><h2 id="faq">Questions, answered</h2>' + "".join(
        f'<details{" open" if i == 0 else ""}><summary>{esc(q)}</summary><div class="a"><p>{esc(a)}</p></div></details>' for i, (q, a) in enumerate(faqs)) + "</section>"
    j = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return h, j


def itemlist(builds, name):
    return {"@type": "ItemList", "name": name, "numberOfItems": len(builds),
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/shop/{b['slug']}", "name": b["title"]} for i, b in enumerate(builds[:100])]}


HOW = """<section class="shopsec"><h2>How it works</h2><p class="sub">Your server, upgraded in four steps.</p><div class="steps4">
<div><b>1</b><h3>Choose</h3><p>Pick a premade or exclusive build by category, theme or version.</p></div>
<div><b>2</b><h3>Pay with PayPal</h3><p>Secure checkout with PayPal or card. No account at PayPal needed for cards.</p></div>
<div><b>3</b><h3>Download instantly</h3><p>Your files unlock the moment payment is confirmed, plus an email copy.</p></div>
<div><b>4</b><h3>Paste & play</h3><p>Paste with WorldEdit or FAWE. <a href="/how-to-paste-a-minecraft-schematic">Step-by-step guide</a>.</p></div></div></section>"""
PERKS = """<div class="perks"><div><b>High quality</b><span>Built by the team behind creator maps with 32M+ combined subscribers</span></div>
<div><b>Easy install</b><span>Clean schematic files and step-by-step help</span></div><div><b>Instant download</b><span>Files unlock right after PayPal checkout</span></div>
<div><b>Exclusives</b><span>Some builds are sold only once, then gone</span></div></div>"""
CUSTOM_CTA = f"""<section class="cta"><h2>Need something unique?</h2><p>Our team builds custom spawns, hubs and maps from scratch, with a free quote in 24 hours.</p>
<div class="ctas"><a class="btn gold" href="/minecraft-builder-for-hire">Hire a builder</a><a class="btn line" href="/sell">Sell your builds</a></div></section>"""


def grid(builds, cat="", theme="", ver="", static=False):
    inner = "".join(card(b) for b in builds) or '<div class="notice empty-shop">New builds are being added. <a href="/minecraft-builder-for-hire">Order a custom build</a> or check back soon.</div>'
    return f"""<div class="shopmain"><div class="toolbar"><button type="button" class="btn line mini" id="f-toggle" aria-controls="shop-filters">Filters</button><span id="shop-count">{len(builds)} build{'s' if len(builds) != 1 else ''}</span><div id="active-chips" class="achips"></div>
<label class="sortl">Sort <select id="shop-sort" aria-label="Sort"><option value="featured">Featured</option><option value="new">Newest</option><option value="popular">Best selling</option><option value="price-asc">Price: low to high</option><option value="price-desc">Price: high to low</option></select></label></div>
<div class="pgrid" id="shop-grid" data-cat="{esc(cat)}" data-theme="{esc(theme)}" data-ver="{esc(ver)}" data-static="{'1' if static else '0'}">{inner}</div></div>"""


def public_build(b):
    keys = ("id", "slug", "title", "short_desc", "price", "compare_price", "category", "themes", "versions", "size", "images",
            "exclusive", "status", "featured", "sales_count", "seller_name", "created_at")
    o = {k: b.get(k) for k in keys}
    o["images"] = (b.get("images") or [])[:1]
    return o


# ------------------------------------------------------------------ pages
def shop_index(builds):
    ch, cj = crumbs([("Shop", "/shop/")])
    fh, fj = faq_block(SHOP_FAQ)
    feat = [b for b in builds if b.get("featured")][:8]
    body = f"""<header class="shophero" style="--hero:url({img('temple')})"><div class="shopwrap">{ch}<div class="herogrid"><div><span class="kicker">Minecraft premade build store</span>
<h1>Minecraft build shop</h1><p class="lead">Spawns, hubs, lobbies, arenas and maps, ready to paste on your server today. Instant download after checkout.</p></div>{search_box()}</div>{tiles(builds)}</div></header>
<main class="shopwrap">
<div class="shoplayout">{filters(builds)}{grid(builds)}</div>
{PERKS}
{HOW}
<section class="shopsec seo-copy"><h2>Premade Minecraft builds, made by pros</h2>
<p>The FWL Studios shop sells ready-made Minecraft builds for server owners and creators: <a href="/shop/category/spawn">server spawns</a>, <a href="/shop/category/hubs">hubs and lobbies</a>, <a href="/shop/category/skyblock">SkyBlock islands</a>, <a href="/shop/category/prison">prison mines</a>, <a href="/shop/category/arenas-pvp">PvP arenas</a> and <a href="/shop/category/bundles">bundles</a>. Every build is reviewed by our team before it goes live, so you get clean files that paste without problems.</p>
<p>Want something no other server has? Look for <a href="/exclusive-minecraft-builds">exclusive builds</a>: they are sold to one buyer only. Need a build designed around your idea? <a href="/minecraft-builder-for-hire">Hire our build team</a>.</p></section>
{fh}{CUSTOM_CTA}</main>"""
    return doc("/shop/", "Minecraft Build Shop: Premade Spawns, Hubs & Maps | FWL Studios",
               "Buy premade and exclusive Minecraft builds: server spawns, hubs, lobbies, SkyBlock, prison and PvP arenas. Instant download after PayPal checkout.",
               body, "shop", [cj, fj, itemlist(builds, "FWL Studios Minecraft builds"),
                              {"@type": "CollectionPage", "@id": SITE + "/shop/", "name": "Minecraft build shop", "isPartOf": {"@id": SITE + "/#site"}}])


def list_page(kind, key, builds, all_builds=None):
    if kind == "category":
        name, single, h1, intro = CATS[key]
        title = f"{h1} – Instant Download | FWL Studios"
        desc = f"{h1}. {intro[:110].rsplit(' ', 1)[0]}… Instant download, PayPal checkout."
        flt = filters(builds, cat=key)
        args = dict(cat=key)
    elif kind == "theme":
        name = THEMES[key]; h1 = f"{name} Minecraft Builds for Sale"
        intro = f"Premade {name.lower()} Minecraft builds: spawns, hubs, arenas and maps with a {name.lower()} theme, ready to paste on your server. Pick a premade build or an exclusive one sold only once."
        title = f"{h1} – Spawns, Hubs & Maps | FWL Studios"; desc = intro[:155]
        flt = filters(builds, theme=key); args = dict(theme=key)
    else:
        name = VERSIONS[key]; h1 = f"Minecraft Builds for {name}"
        intro = f"Premade Minecraft spawns, hubs and maps compatible with {name}. Every build lists the versions it supports so it pastes cleanly on your server."
        title = f"{h1} – Premade Spawns & Hubs | FWL Studios"; desc = intro[:155]
        flt = filters(builds, ver=key); args = dict(ver=key)
    path = f"/shop/{kind}/{key}"
    ch, cj = crumbs([("Shop", "/shop/"), (name, path)])
    body = f"""<header class="shophero" style="--hero:url({img('medieval')})"><div class="shopwrap">{ch}<div class="herogrid"><div><span class="kicker">FWL Studios build shop</span><h1>{esc(h1)}</h1><p class="lead">{esc(intro)}</p></div>{search_box()}</div></div></header>
<main class="shopwrap"><div class="shoplayout">{flt}{grid(builds, static=True, **args)}</div>{HOW}{CUSTOM_CTA}</main>"""
    return path, doc(path, title, desc, body, "shop", [cj, itemlist(builds, h1)], index=len(builds) > 0)


def product_page(b, related):
    cat_name, cat_single, _, _ = CATS.get(b["category"], ("Builds", "Build", "", ""))
    vers = [VERSIONS[v] for v in b.get("versions") or [] if v in VERSIONS]
    themes = [THEMES[t] for t in b.get("themes") or [] if t in THEMES]
    imgs = b.get("images") or [img("future")]
    price = float(b["price"]); sale = b.get("compare_price") and float(b["compare_price"]) > price
    path = f"/shop/{b['slug']}"
    ch, cj = crumbs([("Shop", "/shop/"), (cat_name, f"/shop/category/{b['category']}"), (b["title"], path)])
    t = f"{b['title']} – Premade Minecraft {cat_single}"
    title = (t if len(t) <= 58 else b["title"][:58]) + " | FWL Studios"
    desc = (b.get("short_desc") or f"Premade Minecraft {cat_single.lower()} {b['title']}.").rstrip(".") + \
           f". {money(price)}{', ' + vers[0] if vers else ''}. Instant download."
    desc = desc[:158]
    specs = [("Category", f'<a href="/shop/category/{esc(b["category"])}">{esc(cat_name)}</a>')]
    if vers: specs.append(("Versions", ", ".join(f'<a href="/shop/version/{esc(v)}">{esc(VERSIONS[v])}</a>' for v in b["versions"] if v in VERSIONS)))
    if themes: specs.append(("Theme", ", ".join(f'<a href="/shop/theme/{esc(x)}">{esc(THEMES[x])}</a>' for x in b["themes"] if x in THEMES)))
    if b.get("size"): specs.append(("Size", esc(b["size"])))
    specs.append(("License", "Exclusive: sold once, then removed from the shop" if b.get("exclusive") else "Use on your server(s); no reselling"))
    specs.append(("Delivery", "Instant download after payment"))
    specs.append(("Builder", esc(b.get("seller_name") or "FWL Studios")))
    faqs = [
        (f"How do I install {b['title']}?", "Download the file from your purchases, upload the schematic to your WorldEdit or FAWE schematics folder, then use //schem load and //paste -a where you want it. Our paste guide covers every step."),
        (f"Which Minecraft versions does {b['title']} support?", f"It is made for {', '.join(vers)}." if vers else "Check the versions listed on this page or ask us on Discord before buying."),
        ("Is this build exclusive?", "Yes. It is sold only once and then removed from the shop, so no other server can buy it." if b.get("exclusive") else "No, this is a premade build that other servers can also buy. Look at our exclusive builds if you need one that is sold only once."),
        ("Can it be customised?", "Yes. FWL Studios can add your server name, logo, colours and portals. Ask on Discord for a quote."),
    ]
    fh, fj = faq_block(faqs)
    offer = {"@type": "Offer", "url": SITE + path, "priceCurrency": "USD", "price": "%.2f" % price,
             "availability": "https://schema.org/InStock", "itemCondition": "https://schema.org/NewCondition",
             "priceValidUntil": (datetime.date.today() + datetime.timedelta(days=365)).isoformat(),
             "seller": {"@type": "Organization", "name": "FWL Studios", "@id": SITE + "/#org"}}
    product = {"@type": "Product", "@id": SITE + path + "#product", "name": b["title"], "sku": b["id"], "mpn": b["slug"],
               "description": (b.get("short_desc") or "") + " " + (b.get("description") or "")[:600],
               "image": imgs[:6], "brand": {"@type": "Brand", "name": "FWL Studios"}, "category": f"Minecraft {cat_name}",
               "offers": offer}
    rel = "".join(card(r) for r in related[:4])
    desc_html = "<p>" + "</p><p>".join(esc(x) for x in (b.get("description") or "").split("\n") if x.strip()) + "</p>"
    body = f"""<main class="shopwrap">{ch}
<div id="product" class="product" data-id="{esc(b['id'])}">
<div class="pgallery"><div class="gmain"><img src="{esc(imgs[0])}" alt="{esc(b['title'])} – premade Minecraft {esc(cat_single.lower())}" width="1280" height="800" fetchpriority="high"></div>
<div class="thumbs">{''.join(f'<img src="{esc(u)}" data-full="{esc(u)}" alt="{esc(b["title"])} Minecraft build screenshot {i + 1}" loading="lazy" width="320" height="200">' for i, u in enumerate(imgs))}</div></div>
<div class="pinfo"><div class="badges">{'<span class="badge sale">Sale!</span>' if sale else ''}{'<span class="badge excl">Exclusive · 1 copy</span>' if b.get('exclusive') else ''}</div>
<h1>{esc(b['title'])}</h1><p class="by">Premade Minecraft {esc(cat_single.lower())} by <b>{esc(b.get('seller_name') or 'FWL Studios')}</b></p>
<p class="bigprice" data-price="{price}">{('<s>' + money(b['compare_price']) + '</s> ') if sale else ''}{money(price)}</p>
<p>{esc(b.get('short_desc') or '')}</p>
<div class="ctas"><button id="buy-btn" class="btn gold">{'Get it free' if price == 0 else 'Buy now'}</button>{'' if price == 0 else '<button id="add-btn" class="btn line">Add to cart</button>'}</div>
<div class="trust"><div>⚡ Instant download</div><div>🔒 Secure PayPal checkout</div><div>🧱 Reviewed by FWL Studios</div><div>💬 Help on Discord</div></div>
<table class="specs"><tbody>{''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k, v in specs)}</tbody></table></div></div>
<section class="shopsec seo-copy"><h2>About this build</h2>{desc_html}
<p>Installing is easy: follow our <a href="/how-to-paste-a-minecraft-schematic">guide to pasting a Minecraft schematic</a>, or ask our team to set it up for you.</p></section>
{fh}
{'<section class="shopsec"><h2>More ' + esc(cat_name.lower()) + '</h2><div class="pgrid">' + rel + '</div></section>' if rel else ''}
{CUSTOM_CTA}</main>"""
    return path, doc(path, title, desc, body, "product", [cj, product, fj], og=imgs[0],
                     extra_head='<meta property="product:price:amount" content="%.2f"><meta property="product:price:currency" content="USD">' % price)


def app_page(path, title, h1, page, inner, index=False, desc="FWL Studios Minecraft build shop.", after=""):
    body = f"""<main class="app"><h1 style="font-size:clamp(36px,5vw,58px);margin-bottom:20px">{esc(h1)}</h1><div id="{page}">{inner}</div>{after}</main>"""
    return doc(path, title, desc, body, page, index=index)


# Most wanted builds: what sells best on Minecraft build marketplaces (BuiltByBit sample of
# 693 listings, Dec 2026). Shown on /sell and used to pre-fill the seller form. Not products.
IDEAS = [
    {"key": "compact-lobby", "title": "Compact lobby / small hub", "category": "hubs", "themes": ["medieval", "fantasy"], "size": "150x150", "price": 5.99,
     "note": "Small hubs with portals, NPC and crate spots are the most bought builds of all. Keep it light and detailed."},
    {"key": "survival-spawn", "title": "Survival spawn with market, mine and crates", "category": "survival-smp", "themes": ["medieval"], "size": "400x400", "price": 11.99,
     "note": "Server owners want everything in one paste: market, mine, PvP area, bank, 3+ crates and 16-24 NPC spots."},
    {"key": "seasonal-assets", "title": "Seasonal asset pack (300+ assets)", "category": "assets", "themes": ["christmas"], "size": "300+ assets", "price": 9.99,
     "note": "Christmas, Halloween, Easter and Summer packs sell every year. Publish about six weeks before the holiday."},
    {"key": "detail-assets", "title": "Detail / spawn essentials asset pack (1000+ assets)", "category": "assets", "themes": ["multi"], "size": "1000+ assets", "price": 14.99,
     "note": "Trees, rocks, ruins, stalls, lamps and props that builders paste to finish spawns fast."},
    {"key": "duel-pack", "title": "Duel / practice arena pack (10-15 arenas)", "category": "arenas-pvp", "themes": ["multi"], "size": "10-15 arenas", "price": 7.99,
     "note": "Practice and duel servers buy arenas in packs. Vary the themes, keep them symmetrical."},
    {"key": "ffa-arena", "title": "FFA / KitPvP arena", "category": "arenas-pvp", "themes": ["nature"], "size": "260x260", "price": 4.99,
     "note": "A cheap, big FFA arena with good cover is an easy best-seller."},
    {"key": "prison-mines", "title": "Prison mine pack (25-50 mines)", "category": "prison", "themes": ["multi"], "size": "25-50 mines", "price": 9.99,
     "note": "Prison servers need one mine per rank. Big themed packs and lush caves sell well."},
    {"key": "bedwars-pack", "title": "BedWars map pack", "category": "minigames", "themes": ["multi"], "size": "6-20 maps", "price": 9.99,
     "note": "BedWars maps sell in packs. Balanced islands, clear team colours."},
    {"key": "themed-spawn", "title": "Large themed spawn with a hero statue", "category": "spawn", "themes": ["pirate"], "size": "600x600", "price": 13.99,
     "note": "Pirate, oriental, Greek, Nether and angel spawns with one huge centrepiece sell for $10-17."},
    {"key": "lifesteal-spawn", "title": "Lifesteal / Factions spawn with warzone", "category": "factions", "themes": ["medieval"], "size": "500x500", "price": 7.99,
     "note": "Lifesteal and Factions servers need a safe spawn plus a warzone ring."},
    {"key": "koth-pack", "title": "KOTH pack", "category": "arenas-pvp", "themes": ["multi"], "size": "10-15 KOTHs", "price": 9.99,
     "note": "King of the Hill arenas sold as a pack for Factions and HCF servers."},
    {"key": "mmorpg-world", "title": "MMORPG world map", "category": "rpg", "themes": ["medieval", "fantasy"], "size": "3000x1500", "price": 29.99,
     "note": "Big worlds with towns, dungeons and castles are the highest priced best-sellers."},
    {"key": "player-market", "title": "Player market with shop spots", "category": "survival-smp", "themes": ["medieval"], "size": "48 shop spots", "price": 4.99,
     "note": "A cheap add-on every SMP needs."},
    {"key": "boss-arena", "title": "Dungeon / boss arena", "category": "dungeons", "themes": ["nether"], "size": "400x500", "price": 9.99,
     "note": "Boss rooms and dungeons for RPG and MythicMobs servers."},
    {"key": "afk-zone", "title": "AFK zone", "category": "hubs", "themes": ["fantasy"], "size": "100x80", "price": 6.99,
     "note": "Small AFK areas are cheap to make and sell steadily."},
    {"key": "tropical-lobby", "title": "Tropical lobby", "category": "hubs", "themes": ["tropical"], "size": "260x190", "price": 5.99,
     "note": "Bright island lobbies for summer updates."},
]


# ------------------------------------------------------------------ main
def write(path, content):
    fp = os.path.join(OUT, path.strip("/") + ("/index.html" if path.endswith("/") else ".html"))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(content)


def main():
    builds = load_builds(load_config())
    ALL_BUILDS[:] = builds
    live = bool(builds)
    os.makedirs(os.path.join(OUT, "shop"), exist_ok=True)
    # Public catalogue for the shop front-end (filters, cart drawer) when Supabase is not connected
    open(os.path.join(OUT, "shop", "builds.json"), "w", encoding="utf-8").write(json.dumps([public_build(b) for b in builds], ensure_ascii=False))
    urls = []
    write("/shop/", shop_index(builds)); urls.append(("/shop/", "0.9"))
    for kind, mapping, key in [("category", CATS, "category"), ("theme", THEMES, "themes"), ("version", VERSIONS, "versions")]:
        for k in mapping:
            sel = [b for b in builds if (b.get(key) == k if kind == "category" else k in (b.get(key) or []))]
            path, html_ = list_page(kind, k, sel)
            write(path, html_)
            if sel: urls.append((path, "0.7"))
    for b in builds:
        rel = [r for r in builds if r["category"] == b["category"] and r["id"] != b["id"]]
        path, html_ = product_page(b, rel)
        write(path, html_); urls.append((path, "0.8"))
    loading = '<p class="fine">Loading…</p>'
    write("/cart", app_page("/cart", "Your cart | FWL Studios Shop", "Your cart", "cart", loading))
    write("/account", app_page("/account", "Log in or create an account | FWL Studios", "Your account", "account", loading))
    write("/purchases", app_page("/purchases", "My purchases | FWL Studios", "My purchases", "purchases", loading))
    write("/admin", app_page("/admin", "Admin | FWL Studios", "Admin panel", "admin", loading))
    write("/build", app_page("/build", "Build | FWL Studios Shop", "Build", "build", loading).replace('<div id="build">', '<div id="build-live">'))
    sell_intro = """<div class="panel"><h2>Sell your Minecraft builds</h2><p>Join FWL Studios as a freelancer builder. Submit your spawns, hubs, arenas and maps, our team reviews them, and approved builds go live in the shop where server owners and creators buy them. You earn from every sale and get paid via PayPal.</p>
<div class="ctas"><a class="btn gold" href="/account?mode=register&amp;next=/sell">Join as a freelancer</a><a class="btn line" href="/account?next=/sell">Log in</a></div></div>"""
    rows = "".join(f'<tr><td><b>{esc(i["title"])}</b><div class="fine" style="margin-top:4px">{esc(i["note"])}</div></td><td><a href="/shop/category/{esc(i["category"])}">{esc(CATS[i["category"]][0])}</a></td>'
                   f'<td>{esc(i["size"])}</td><td>{money(i["price"])}</td></tr>' for i in IDEAS)
    wanted = f"""<section class="panel" id="most-wanted" style="margin-top:28px"><h2>Most wanted Minecraft builds</h2>
<p>These are the build types server owners buy most on Minecraft build marketplaces right now. Building one of these gives your listing the best chance to sell. Suggested prices are for the premade version; exclusive versions sell for more.</p>
<div class="tablewrap"><table><thead><tr><th>Build</th><th>Category</th><th>Typical size</th><th>Suggested price</th></tr></thead><tbody>{rows}</tbody></table></div></section>"""
    write("/sell", app_page("/sell", "Sell Minecraft Builds Online | Become an FWL Studios Freelancer", "Sell your builds", "sell", sell_intro, index=True,
                            desc="Sell your Minecraft builds on the FWL Studios shop: submit spawns, hubs and maps, get reviewed, and earn from every sale. Free to join.", after=wanted))
    open(os.path.join(OUT, "build-ideas.json"), "w", encoding="utf-8").write(json.dumps(IDEAS, ensure_ascii=False))
    urls.append(("/sell", "0.6"))

    # sitemap + llms
    sm = os.path.join(OUT, "sitemap.xml")
    if os.path.exists(sm):
        s = open(sm, encoding="utf-8").read()
        add = "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n" for u, p in urls if f"<loc>{SITE}{u}</loc>" not in s)
        open(sm, "w", encoding="utf-8").write(s.replace("</urlset>", add + "</urlset>"))
    lt = os.path.join(OUT, "llms.txt")
    if os.path.exists(lt) and "## Build shop" not in open(lt, encoding="utf-8").read():
        lines = ["", "## Build shop", "", f"- [Minecraft build shop]({SITE}/shop/): premade and exclusive Minecraft spawns, hubs, lobbies, arenas and maps; instant download after PayPal checkout",
                 f"- [Sell your builds]({SITE}/sell): freelancers can sell their Minecraft builds on FWL Studios"]
        lines += [f"- [{b['title']}]({SITE}/shop/{b['slug']}): {money(b['price'])}, {CATS.get(b['category'], ('',))[0]}" for b in builds[:200]]
        open(lt, "a", encoding="utf-8").write("\n".join(lines) + "\n")
    # 404: send /shop/<slug> to the live renderer until its page is generated
    nf = os.path.join(OUT, "404.html")
    if os.path.exists(nf):
        s = open(nf, encoding="utf-8").read()
        if "fwl-shop-404" not in s:
            js = ('<script id="fwl-shop-404">(function(){var m=location.pathname.match(/^\\/shop\\/([a-z0-9-]{3,80})\\/?$/);'
                  'if(m){location.replace("/build?b="+m[1]);}})();</script>')
            open(nf, "w", encoding="utf-8").write(s.replace("</body>", js + "\n</body>"))
    print("shop: wrote", len(urls), "indexable shop URLs", "(live data)" if live else "(no data)")


if __name__ == "__main__":
    main()
