"""FWL Studios deploy step (runs in GitHub Actions before publishing).

1. Moves images and fonts embedded as base64 in index.html, creators.html and terms.html
   into assets/img/<hash>.<ext>, so pages load fast and Google can index the images.
2. Adds SEO structured data, AI-discovery links and internal links to those pages.
Safe to run many times: it only changes what still needs changing.
"""
import base64, hashlib, json, os, re

EXT = {"image/png": "png", "image/jpeg": "jpg", "image/webp": "webp", "image/gif": "gif",
       "image/svg+xml": "svg", "font/woff2": "woff2", "font/woff": "woff"}
DATA = re.compile(r"data:([a-z0-9/+.-]+);base64,([A-Za-z0-9+/=]{2000,})")
SITE = "https://fwlstudios.com"
DISCORD = "https://discord.gg/57sGRQnecb"
MARK = "<!--fwl-seo-->"
os.makedirs("assets/img", exist_ok=True)


def extract(s):
    def sub(m):
        ext = EXT.get(m.group(1))
        if not ext:
            return m.group(0)
        raw = base64.b64decode(m.group(2))
        name = "assets/img/%s.%s" % (hashlib.sha1(raw).hexdigest()[:12], ext)
        if not os.path.exists(name):
            open(name, "wb").write(raw)
        return "/" + name
    return DATA.sub(sub, s)


ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "FWL Studios", "url": SITE + "/",
       "logo": SITE + "/assets/img/6626cf1b06c5.png", "sameAs": [DISCORD],
       "description": "FWL Studios is a Minecraft build team that builds custom spawns, hubs, lobbies and maps, sells premade and exclusive Minecraft builds, and makes plugins, mods, models and textures for servers and YouTube creators.",
       "knowsAbout": ["Minecraft building", "Minecraft server spawns", "Minecraft hubs and lobbies", "Custom Minecraft maps",
                      "Premade Minecraft builds", "Minecraft plugins", "Minecraft mods", "Minecraft maps for YouTube videos"]}
SERVICE = {"@type": "ProfessionalService", "@id": SITE + "/#service", "name": "FWL Studios", "url": SITE + "/",
           "image": SITE + "/og-image.png", "provider": {"@id": SITE + "/#org"}, "areaServed": "Worldwide",
           "priceRange": "$$", "serviceType": "Minecraft building services",
           "description": "Custom Minecraft spawns, hubs, lobbies, maps, terraforming, premade and exclusive builds, plugins, mods, models and textures. Free quote within 24 hours.",
           "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Minecraft build services", "itemListElement": [
               {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "url": SITE + u}} for n, u in [
                   ("Minecraft builder for hire", "/minecraft-builder-for-hire"), ("Custom Minecraft spawns and hubs", "/minecraft-spawn-builds"),
                   ("Minecraft lobby builds", "/minecraft-lobby-builds"), ("Custom Minecraft maps", "/custom-minecraft-maps"),
                   ("Premade Minecraft builds", "/premade-minecraft-builds"), ("Exclusive Minecraft builds", "/exclusive-minecraft-builds"),
                   ("Minecraft video maps for creators", "/creators")]]}}


def faqs_from(s):
    out = []
    for q, a in re.findall(r"<details[^>]*><summary>(.*?)</summary><div class=\"a\">(.*?)</div></details>", s, re.S):
        a = re.sub(r"<[^>]+>", "", a).replace("&amp;", "&").replace("›", "").strip()
        out.append({"@type": "Question", "name": re.sub(r"<[^>]+>", "", q).strip(),
                    "acceptedAnswer": {"@type": "Answer", "text": a}})
    return out


LINKS = ('<a href="/minecraft-builder-for-hire">Hire a builder</a><a href="/premade-minecraft-builds">Premade builds</a>'
         '<a href="/exclusive-minecraft-builds">Exclusive builds</a><a href="/guides">Guides</a><a href="/about">About</a>')

STRIP = """<section style="padding:70px 0 10px"><div class="wrap"><div class="center"><span class="kicker">Need it today?</span><h2 style="font-size:clamp(34px,4vw,52px)">Three ways to get your build</h2></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;margin-top:30px">
<a href="/premade-minecraft-builds" style="display:block;background:#1d1c1b;border:2px solid #3a3938;padding:26px"><b style="color:#ffc23d;font-size:12px;letter-spacing:.14em;text-transform:uppercase">Fastest</b><h3 style="font-size:22px;margin:8px 0">Premade builds</h3><p style="color:#c9c9c9">Finished spawns, hubs and lobbies, ready to paste on your server today.</p></a>
<a href="/exclusive-minecraft-builds" style="display:block;background:#1d1c1b;border:2px solid #3a3938;padding:26px"><b style="color:#ffc23d;font-size:12px;letter-spacing:.14em;text-transform:uppercase">One owner</b><h3 style="font-size:22px;margin:8px 0">Exclusive builds</h3><p style="color:#c9c9c9">Finished builds sold only once. Unique like custom, fast like premade.</p></a>
<a href="/minecraft-builder-for-hire" style="display:block;background:#1d1c1b;border:2px solid #3a3938;padding:26px"><b style="color:#ffc23d;font-size:12px;letter-spacing:.14em;text-transform:uppercase">Made for you</b><h3 style="font-size:22px;margin:8px 0">Hire a builder</h3><p style="color:#c9c9c9">A custom build designed from scratch, with a protected deadline.</p></a>
</div></div></section>
"""


def seo(path, s, page_url, faq=True):
    if MARK in s:
        return s
    graph = [ORG, {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "FWL Studios", "publisher": {"@id": SITE + "/#org"}}, SERVICE]
    if faq:
        f = faqs_from(s)
        if f:
            graph.append({"@type": "FAQPage", "mainEntity": f})
    head = (MARK + '\n<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">\n'
            '<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">\n'
            '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>\n")
    s = s.replace("</head>", head + "</head>", 1)
    # logo alt text
    s = s.replace('<img src="/assets/img/6626cf1b06c5.png" alt="">', '<img src="/assets/img/6626cf1b06c5.png" alt="FWL Studios logo">')
    # internal links in footer and nav
    s = re.sub(r'(<footer>.*?<div class="links">)', lambda m: m.group(1) + LINKS, s, count=1, flags=re.S)
    if path == "index.html":
        s = s.replace('<a href="creators.html" class="navhot">', '<a href="/premade-minecraft-builds">Buy builds</a><a href="creators.html" class="navhot">', 1)
        s = s.replace('<section class="band">', STRIP + '<section class="band">', 1)
    return s


for path, url in [("index.html", "/"), ("creators.html", "/creators"), ("terms.html", "/terms")]:
    if not os.path.exists(path):
        continue
    s = open(path, encoding="utf-8").read()
    n = s
    n = extract(n)
    n = seo(path, n, url, faq=(path != "terms.html"))
    if n != s:
        open(path, "w", encoding="utf-8").write(n)
        print("updated", path, len(s), "->", len(n))


# /terms-conditions: the URL printed on PayPal invoices. Always a fresh copy of /terms
# (same text, canonical points to /terms so search engines see one page).
if os.path.exists("terms.html"):
    t = open("terms.html", encoding="utf-8").read()
    t = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://fwlstudios.com/terms">', t, count=1)
    t = t.replace("<title>Terms of Service | FWL Studios</title>", "<title>Terms and Conditions | FWL Studios</title>", 1)
    open("terms-conditions.html", "w", encoding="utf-8").write(t)
