"""Phase 2 pages. Registers itself into PAGES, G and the footer when imported."""
from fwl import *
from pages_services import PAGES
from pages_guides import G, GUIDE_CRUMB

FR = "https://framerusercontent.com/images/"
SVC = ("Services", "/minecraft-builder-for-hire")


def fig(src, alt, cap):
    return '<figure><img src="%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>' % (src, esc(alt), cap)


# ---------------------------------------------------------------- SERVER TYPES
st_faq = [
    ("What Minecraft server types do you build for?", "FWL Studios builds spawns, hubs, lobbies, arenas and maps for SMP, survival, skyblock, prison, factions, lifesteal, KitPvP and BoxPvP, minigame networks, RPG and roleplay servers."),
    ("Can you build the whole server, not just the spawn?", "Yes. We can build the spawn, warzones, mines, arenas, shops and maps, and our developers can add the plugins and mechanics, all in one ticket."),
    ("Do you have ready-made builds for my server type?", "Often, yes. Ask for premade or exclusive builds for your server type in a ticket on our Discord."),
]
PAGES.append(dict(
    slug="minecraft-server-builds",
    title="Minecraft Server Builds: SMP, Skyblock, Prison, Factions & More | FWL Studios",
    desc="Minecraft server builds for every server type: SMP and survival spawns, skyblock islands, prison mines, factions warzones, lifesteal, PvP arenas and network hubs.",
    h1="Minecraft server builds", kicker="Built for your game mode",
    lead="Every server type needs different builds. We build spawns, hubs, mines, warzones, arenas and maps designed around how your game mode is actually played.",
    hero_img="medieval", crumbs=[SVC, ("Server builds", "/minecraft-server-builds")], faqs=st_faq, nav_on="/minecraft-builder-for-hire",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>FWL Studios builds for every common Minecraft server type: SMP and survival, skyblock, prison, factions, lifesteal, KitPvP and BoxPvP, minigame networks, RPG and roleplay. You can order custom builds, buy premade or exclusive ones, and add plugins and mechanics from the same team.</p></div>
<h2>SMP &amp; survival</h2>
<p>A spawn with shops, rules, crates and a clear way out to the wild, plus portals and info points. See <a href="/minecraft-smp-spawn">Minecraft SMP spawns</a>.</p>
<h2>Skyblock</h2>
<p>A floating spawn island, starter islands, warp areas and event zones that look good from every angle in the void.</p>
<h2>Prison</h2>
<p>Rank mines, a central spawn, cell blocks, shops and a PvP mine, laid out so players always know where the next rank is.</p>
<h2>Factions &amp; lifesteal</h2>
<p>Spawns with safe zones, warzones and outposts built for combat: clear borders, cover and sightlines that make fights fun.</p>
<h2>KitPvP, BoxPvP &amp; arenas</h2>
<p>Compact arenas and boxes with balanced cover and themed decoration, built for performance.</p>
<h2>Minigame networks</h2>
<p>Lobbies that send players to every game in seconds, plus the game maps themselves. See <a href="/minecraft-lobby-builds">Minecraft lobby builds</a>.</p>
<h2>RPG &amp; roleplay</h2>
<p>Towns, dungeons, quest hubs and realistic cities with interiors, like the full city we built for Forge Labs in 2 days. See <a href="/custom-minecraft-maps">custom Minecraft maps</a>.</p>
{gallery(["future", "temple", "candycastle", "valley"])}
{cta()}
{related([("/premade-minecraft-builds", "Premade builds", "Ready-made builds for your server type."),
          ("/minecraft-plugin-development", "Plugin development", "Mechanics and minigames for your server."),
          ("/minecraft-server-spawn-ideas", "Spawn ideas", "12 themes that work.")])}
"""))

# ---------------------------------------------------------------- SMP SPAWN
smp_faq = [
    ("What should an SMP spawn include?", "A memorable centrepiece, a shop or market area, rules and info boards, crates or rewards if your server uses them, portals or warps, and an obvious exit to the survival world."),
    ("How big should an SMP spawn be?", "Most SMP spawns work well between roughly 100×100 and 250×250 blocks, compact enough to load fast and for players to find everything in seconds."),
    ("Can I buy a ready-made SMP spawn?", "Yes. FWL Studios sells premade SMP spawns and exclusive ones that are sold only once. Ask on Discord for the current list."),
    ("How long does a custom SMP spawn take?", "It depends on size and detail; small hubs can be done in under a day. Your deadline is agreed in writing, with a refund for every day we are late."),
]
PAGES.append(dict(
    slug="minecraft-smp-spawn",
    title="Minecraft SMP Spawn: Custom, Premade & Exclusive | FWL Studios",
    desc="Get a Minecraft SMP spawn that makes players stay: custom-built, premade or exclusive (sold once). Shops, crates, portals and a stunning centrepiece. Free quote in 24h.",
    h1="Minecraft SMP spawn", kicker="Custom, premade or exclusive",
    lead="Your SMP spawn decides if new players stay or log off. Get one custom-built around your server, or pick a finished premade or exclusive spawn and launch this week.",
    hero_img="medieval", crumbs=[SVC, ("Server builds", "/minecraft-server-builds"), ("SMP spawn", "/minecraft-smp-spawn")], faqs=smp_faq, nav_on="/minecraft-builder-for-hire",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>FWL Studios builds custom SMP spawns and sells premade and exclusive (sold-once) SMP spawns. Every spawn has a clear centrepiece, shops, rules, portals and an obvious way into the survival world, and is built to run smoothly.</p></div>
<h2>Three ways to get your SMP spawn</h2>
<div class="cards">
<a class="card" href="/premade-minecraft-builds"><span class="tag">Fastest</span><h3>Premade</h3><p>Finished SMP spawn, ready to paste today.</p></a>
<a class="card" href="/exclusive-minecraft-builds"><span class="tag">One owner</span><h3>Exclusive</h3><p>Finished spawn sold to your server only.</p></a>
<a class="card" href="/minecraft-spawn-builds"><span class="tag">Made for you</span><h3>Custom</h3><p>Designed around your theme and players.</p></a>
</div>
<h2>What a great SMP spawn has</h2>
<ul>
<li><strong>A centrepiece</strong> new players see the moment they join.</li>
<li><strong>Shops or a market</strong> close to the spawn point.</li>
<li><strong>Rules, Discord and store info</strong> where players look first.</li>
<li><strong>Crates and rewards</strong> in a space that invites people to gather.</li>
<li><strong>An exit to the wild</strong> that nobody can miss.</li>
<li><strong>Performance</strong>: sensible entity counts and a compact footprint.</li>
</ul>
{gallery(["medieval", "future", "wizard", "hallowtown"])}
<p>Installing a premade spawn yourself? Follow <a href="/how-to-paste-a-minecraft-schematic">how to paste a Minecraft schematic</a>, or let us set it up.</p>
{cta()}
{related([("/minecraft-server-spawn-ideas", "Spawn ideas", "12 themes and design rules."),
          ("/minecraft-builder-cost", "What a spawn costs", "Typical price ranges."),
          ("/minecraft-server-builds", "Builds for every server type", "Skyblock, prison, factions and more.")])}
"""))

# ---------------------------------------------------------------- YOUTUBE MAPS
yt_faq = [
    ("Can you build a Minecraft map for my YouTube video?", "Yes. FWL Studios builds video maps for YouTube, TikTok and Twitch creators, including the script, mods, plugins, models and textures, so the world is ready to record."),
    ("How fast can you build a video map?", "Our fastest video map was delivered in 16 hours. Tell us your upload date and we plan the build backwards from it."),
    ("Will you keep my video idea secret?", "Yes. We never show your project before it is live, and we can assign a builder who signs an NDA."),
    ("Is there a discount for creators?", "Yes. Creators get 50% off their first video project with code CREATOR50."),
]
PAGES.append(dict(
    slug="minecraft-youtube-video-maps",
    title="Custom Minecraft Maps for YouTube Videos | FWL Studios",
    desc="Custom Minecraft maps for YouTube, TikTok and Twitch videos: challenge maps, race maps, worlds up to 5000×5000, with script, mods and plugins. 50% off your first video.",
    h1="Minecraft maps for YouTube videos", kicker="Built for the camera",
    lead="We build the world, you hit record. Challenge maps, race maps, giant themed worlds and everything inside Minecraft your video needs, delivered before your upload date.",
    hero_img="candyisle", crumbs=[SVC, ("YouTube video maps", "/minecraft-youtube-video-maps")], faqs=yt_faq, nav_on="/creators",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>FWL Studios builds custom Minecraft maps for YouTube, TikTok and Twitch videos, up to 5000×5000 blocks, with the video script, mods, plugins, models and textures included. We have built for creators like Eystreem, Forge Labs, Ryguyrocky, Papa Joel and SouKa (32M+ combined subscribers). First video project: 50% off with code CREATOR50.</p></div>
<h2>Video maps we build</h2>
<ul>
<li><strong>Challenge maps</strong>: survive, escape, find, build battles.</li>
<li><strong>Race maps</strong>, like our three-part Pokémon Wars race over 1000×1000 blocks.</li>
<li><strong>Giant themed worlds</strong>, like the 5000×5000 Mario World for SouKa.</li>
<li><strong>Full games</strong>, like Candyland with quests and minigames, built in 13 days.</li>
<li><strong>Cities and sets</strong>, like the city with interiors for Forge Labs, built in 2 days.</li>
</ul>
<h2>What makes a map work on camera</h2>
<p>Big moments players can react to, clear routes so viewers always know what's happening, details that read well at YouTube resolution, and mechanics that run the challenge for you. Need ideas? Read <a href="/minecraft-youtube-video-ideas">Minecraft YouTube video ideas</a>.</p>
{gallery(["candyisle", "race", "volcano", "kraken"])}
{cta("Claim 50% off your first video", "Open a ticket, mention CREATOR50 and tell us about your video. Free quote within 24 hours.", "Claim 50% off")}
{related([("/creators", "FWL for creators", "The full creator offer."),
          ("/minecraft-youtube-video-ideas", "Video ideas", "Map ideas that get views."),
          ("/custom-minecraft-mods", "Custom mods", "New items, mobs and abilities for your video.")])}
"""))

# ---------------------------------------------------------------- PLUGINS
pl_faq = [
    ("Can you develop custom Minecraft plugins?", "Yes. FWL Studios develops custom plugins for minigames, quests, events, timers and game rules, built alongside your map so everything works together."),
    ("Which server software do you support?", "Tell us your server software and version in your ticket (for example Paper or Spigot) and we confirm compatibility before you pay."),
    ("Do I get support after delivery?", "Yes. Every project includes 30 days of support after delivery."),
]
PAGES.append(dict(
    slug="minecraft-plugin-development",
    title="Custom Minecraft Plugin Development | FWL Studios",
    desc="Hire Minecraft plugin developers for minigames, quests, events and custom mechanics, built together with your map by one team. Free quote in 24h, 30 days support.",
    h1="Minecraft plugin development", kicker="Mechanics that run your game",
    lead="Minigames, quests, events, timers and custom rules, developed by the same team that builds your map, so the build and the code fit together from day one.",
    hero_img="candycastle", crumbs=[SVC, ("Plugin development", "/minecraft-plugin-development")], faqs=pl_faq, nav_on="/minecraft-builder-for-hire",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>FWL Studios develops custom Minecraft plugins (minigames, quests, events, timers and game rules) together with builds and maps. One ticket covers the world and the code, with a free quote in 24 hours, daily updates and 30 days of support.</p></div>
<h2>What we develop</h2>
<ul><li>Minigames and game modes</li><li>Quests, NPC dialogue and progression</li><li>Events, timers and challenge rules for videos</li><li>Custom items and abilities (with <a href="/custom-minecraft-mods">mods</a> when needed)</li></ul>
<h2>Why build and code with one team</h2>
<p>When builders and developers work in separate places, maps end up with mechanics bolted on. In our projects, like the Candyland game with quests and minigames built in 13 days, the map is built around the mechanics from the start.</p>
{cta()}
{related([("/custom-minecraft-mods", "Custom mods", "Items, mobs and abilities."),
          ("/minecraft-models-and-textures", "Models & textures", "Custom looks for your world."),
          ("/minecraft-server-builds", "Server builds", "Builds for every game mode.")])}
"""))

# ---------------------------------------------------------------- MODS
md_faq = [
    ("Can you make a custom Minecraft mod for my video or server?", "Yes. FWL Studios makes custom mods with new items, mobs and abilities, mostly for creators who need something viewers can't find anywhere else."),
    ("Do mods come with the map?", "They can. We build maps, mods, plugins, models and textures in one ticket so everything works together."),
    ("Will you keep my mod private?", "Yes. We never share your project before it's live, and NDAs are available."),
]
PAGES.append(dict(
    slug="custom-minecraft-mods",
    title="Custom Minecraft Mods for Creators & Servers | FWL Studios",
    desc="Commission custom Minecraft mods: new items, mobs, bosses and abilities for YouTube videos and servers, made together with your map. Free quote in 24 hours.",
    h1="Custom Minecraft mods", kicker="Items, mobs and abilities",
    lead="New items, mobs, bosses and abilities that make your video or server impossible to find anywhere else, made by the same team that builds your world.",
    hero_img="kraken", crumbs=[SVC, ("Custom mods", "/custom-minecraft-mods")], faqs=md_faq, nav_on="/minecraft-builder-for-hire",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>FWL Studios makes custom Minecraft mods (new items, mobs, bosses and abilities) for creators and servers, built together with maps, plugins, models and textures in one ticket.</p></div>
<h2>Popular mod requests</h2>
<ul><li>Overpowered items and weapons for challenge videos</li><li>Custom mobs and boss fights</li><li>New abilities and transformations</li><li>Themed content for a series, like Tarkov in Minecraft</li></ul>
<p>For creators, mods are part of our <a href="/creators">creator offer</a>, with 50% off the first video project.</p>
{cta()}
{related([("/minecraft-plugin-development", "Plugin development", "Server-side mechanics."),
          ("/minecraft-models-and-textures", "Models & textures", "Give mods their own look."),
          ("/minecraft-youtube-video-maps", "YouTube video maps", "The world for your mod.")])}
"""))

# ---------------------------------------------------------------- MODELS
mt_faq = [
    ("Do you make custom Minecraft models?", "Yes. Characters, props, bosses and mascots modelled for your server or video."),
    ("Can you make a resource pack for my server?", "Yes. Custom textures and resource packs that give your server or series a recognisable look."),
]
PAGES.append(dict(
    slug="minecraft-models-and-textures",
    title="Custom Minecraft Models, Textures & Resource Packs | FWL Studios",
    desc="Custom Minecraft models, textures and resource packs: characters, props, bosses and mascots for servers and YouTube creators. Made with your builds by one team.",
    h1="Minecraft models &amp; textures", kicker="A look nobody else has",
    lead="Characters, props, bosses, mascots, textures and resource packs that give your world its own identity, made alongside your builds.",
    hero_img="volcano", crumbs=[SVC, ("Models & textures", "/minecraft-models-and-textures")], faqs=mt_faq, nav_on="/minecraft-builder-for-hire",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>FWL Studios makes custom Minecraft models (characters, props, bosses, mascots), textures and resource packs for servers and creators, as part of the same team that builds maps and develops plugins and mods.</p></div>
<h2>What we make</h2>
<ul><li>Characters and mascots for your brand or series</li><li>Bosses and creatures</li><li>Props and set pieces for builds</li><li>Custom block and item textures</li><li>Full resource packs</li></ul>
{cta()}
{related([("/custom-minecraft-mods", "Custom mods", "Bring models to life."),
          ("/custom-minecraft-maps", "Custom maps", "Worlds to put them in."),
          ("/portfolio", "Portfolio", "See our projects.")])}
"""))

# ---------------------------------------------------------------- TERRAFORMING
tf_faq = [
    ("What is Minecraft terraforming?", "Terraforming is shaping the land by hand or with tools: mountains, cliffs, rivers, caves and biomes, plus custom organics like trees and rocks, so a world looks designed instead of generated."),
    ("Can you terraform around my existing builds?", "Yes. Tell us what exists and what you want, and we plan the terrain around it."),
]
PAGES.append(dict(
    slug="minecraft-terraforming",
    title="Minecraft Terraforming & Custom Terrain Service | FWL Studios",
    desc="Professional Minecraft terraforming: custom mountains, rivers, caves, biomes and organics for spawns, maps and survival worlds. Free quote within 24 hours.",
    h1="Minecraft terraforming", kicker="Terrain that feels alive",
    lead="Mountains, cliffs, rivers, caves, biomes and custom trees and rocks, shaped to make your spawn or map look designed instead of generated.",
    hero_img="volcano", crumbs=[SVC, ("Terraforming", "/minecraft-terraforming")], faqs=tf_faq, nav_on="/minecraft-builder-for-hire",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>FWL Studios offers custom Minecraft terraforming: mountains, rivers, caves, biomes and organics such as trees and rocks, for spawns, maps and survival worlds of any size up to 5000×5000.</p></div>
{gallery(["volcano", "valley", "kraken", "candyisle"])}
{cta()}
{related([("/custom-minecraft-maps", "Custom maps", "Full worlds from scratch."),
          ("/minecraft-spawn-builds", "Spawns & hubs", "Terrain plus a centrepiece."),
          ("/minecraft-builder-for-hire", "Hire a builder", "How it works.")])}
"""))

# ---------------------------------------------------------------- BRANDS
br_faq = [
    ("Do you build Minecraft worlds for brands and events?", "Yes. FWL Studios builds branded Minecraft worlds, recreations and event maps for companies, agencies and communities, with plugins, models and textures if needed."),
    ("Can you sign an NDA for an unannounced campaign?", "Yes. Tell us before work starts and we assign a builder who can sign one."),
]
PAGES.append(dict(
    slug="minecraft-builds-for-brands",
    title="Minecraft Builds for Brands, Agencies & Events | FWL Studios",
    desc="Branded Minecraft worlds for companies, agencies and events: recreations, campaign maps and experiences, with NDAs, written deadlines and one full-service team.",
    h1="Minecraft builds for brands", kicker="Campaigns, events and recreations",
    lead="Branded Minecraft worlds, recreations of real places and products, and event maps, built by a team used to working with creators who have millions of viewers.",
    hero_img="construct", crumbs=[SVC, ("Builds for brands", "/minecraft-builds-for-brands")], faqs=br_faq, nav_on="/minecraft-builder-for-hire",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>FWL Studios builds Minecraft worlds for brands, agencies and events: recreations, campaign maps and playable experiences, with NDAs, written deadlines with per-day refunds, and building, development, models and textures in one team.</p></div>
<h2>What we can build</h2>
<ul><li>Recreations of real places, products and offices</li><li>Campaign and launch maps for creators to play on</li><li>Event and community worlds</li><li>Playable experiences with custom mechanics</li></ul>
{gallery(["construct", "valley", "future", "barn"])}
{cta("Talk about your campaign", "Open a ticket on our Discord. NDA available before you share any details.", "Start a conversation")}
{related([("/about", "About FWL Studios", "Company facts and guarantees."),
          ("/portfolio", "Portfolio", "Projects we've delivered."),
          ("/minecraft-youtube-video-maps", "Creator maps", "Maps for creator campaigns.")])}
"""))

# ---------------------------------------------------------------- PORTFOLIO
proj = [
    (FR + "blSx4AD4eP8WmYOeE7gc4u5FpE.png", "Tarkov in Minecraft", "A complete custom project from one team: building, development, models, textures, plugins and mods."),
    (FR + "Vp8XIhp11iL28kDKkISw1qJBXQI.png", "Star Wars hub", "Designed, built and delivered in only 16 hours."),
    (FR + "8K2RaQa9HhM6vWRgSlIvshEUys.png", "City build for Forge Labs", "A full city with interiors, built in just 2 days."),
    (FR + "nJxZK79Pq5RGyRbQqi5AuA8hw.png", "Mario World for SouKa", "A 5000×5000 world built for a single YouTube video."),
    (FR + "UhNOIuUkGkxyNB1e8n98n06tCBU.png", "Candyland", "A full game with quests and minigames, done in 13 days."),
    (FR + "68LBaG6flNs1X8wZ08uhMNaxwg.png", "Pokémon Wars race", "A three-part race map over 1000×1000 blocks for a creator's video."),
]
local = [(k, ALT[k].split(",")[0], ALT[k].split(", ", 1)[1][0].upper() + ALT[k].split(", ", 1)[1][1:] + ".") for k in
         ["future", "candyplaza", "medieval", "kraken", "wizard", "temple", "race", "candyisle", "hallowtown", "volcano", "valley", "farm", "candycastle", "barn", "construct"]]
port_body = '<div class="answer"><span class="k">Short answer</span><p>FWL Studios has built Minecraft spawns, hubs, maps and full games for servers and creators including Eystreem, Forge Labs, Ryguyrocky, Papa Joel, Techy and SouKa. Highlights: Tarkov in Minecraft, a Star Wars hub in 16 hours, a full city for Forge Labs in 2 days, a 5000×5000 Mario World and the Candyland game in 13 days. 247+ more projects are in our Discord.</p></div>'
port_body += "<h2>Featured projects</h2>" + "".join(
    "<h3>%s</h3><p>%s</p>%s" % (t, d, fig(src, t + " Minecraft project by FWL Studios", t)) for src, t, d in proj)
port_body += "<h2>Spawns, hubs and maps</h2>" + "".join(
    "<h3>%s</h3><p>%s</p>%s" % (t, d, fig(img(k), ALT[k], t)) for k, t, d in local)
port_body += '<p>See 247+ more worlds in the portfolio channel of <a href="%s">our Discord</a>.</p>' % DISCORD
port_body += cta("Want a world like these?", "Open a ticket, show us what you like and get a free quote within 24 hours.")
PAGES.append(dict(
    slug="portfolio",
    title="Minecraft Build Portfolio: Spawns, Hubs, Maps & Games | FWL Studios",
    desc="Portfolio of FWL Studios Minecraft builds: Tarkov in Minecraft, Star Wars hub, Forge Labs city, 5000×5000 Mario World, Candyland and 15+ spawns, hubs and maps.",
    h1="Our Minecraft build portfolio", kicker="Worlds we've built",
    lead="Spawns, hubs, maps and full games built for servers and creators with millions of subscribers.",
    hero_img="future", crumbs=[("Portfolio", "/portfolio")], body=port_body))

# ---------------------------------------------------------------- VIDEO IDEAS (guide)
vi_faq = [
    ("What are good Minecraft video ideas with custom maps?", "Popular formats include survival challenges on a themed map, races between friends, manhunt on custom terrain, escape maps, build battles, 'beat the game' maps based on another game, and giant themed worlds to explore."),
    ("Do I need a custom map for a Minecraft video?", "Not always, but a custom map makes your video impossible to copy, gives viewers something new to look at, and lets the challenge run itself with plugins."),
    ("How much does a custom video map cost?", "It depends on size and mechanics. FWL Studios gives a free quote within 24 hours, and creators get 50% off their first video project with code CREATOR50."),
]
G.append(dict(
    slug="minecraft-youtube-video-ideas", kind="article",
    title="15 Minecraft YouTube Video Ideas That Need a Custom Map (2026)",
    desc="Minecraft YouTube video ideas built around custom maps: challenges, races, manhunts, escape maps and giant themed worlds, plus what makes each one get views.",
    h1="Minecraft YouTube video ideas", kicker="For creators",
    lead="Fifteen video formats that work better with a custom map, why they get views, and what the map needs to make the video easy to record.",
    hero_img="race", crumbs=[GUIDE_CRUMB, ("Minecraft YouTube video ideas", "/minecraft-youtube-video-ideas")], faqs=vi_faq, nav_on="/guides",
    meta_line="By the FWL Studios build team · Updated December 2026",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>The Minecraft video formats that benefit most from a custom map are themed survival challenges, races, manhunts, escape maps, build battles, recreations of other games and giant worlds to explore. A custom map makes the video unique and lets plugins run the challenge while you record.</p></div>
<h2>15 ideas</h2>
<ol>
<li><strong>Survive on a themed island</strong> (candy, lava, ocean) with custom dangers.</li>
<li><strong>Race through themed tracks</strong>, like a Pokémon-style race map.</li>
<li><strong>Manhunt on custom terrain</strong> with chokepoints and hiding spots.</li>
<li><strong>Escape the map</strong>: puzzles and traps players must solve.</li>
<li><strong>Beat another game in Minecraft</strong>, like Tarkov in Minecraft.</li>
<li><strong>Explore a giant world</strong>, like a 5000×5000 Mario World.</li>
<li><strong>Build battle on custom plots.</strong></li>
<li><strong>100 days on a custom map</strong> with hidden secrets.</li>
<li><strong>Hide and seek</strong> in a detailed city.</li>
<li><strong>Boss rush</strong> with custom mobs and models.</li>
<li><strong>Minigame tournament</strong> with custom arenas.</li>
<li><strong>OP items challenge</strong> with a custom mod.</li>
<li><strong>Seasonal specials</strong>: Halloween town, winter village.</li>
<li><strong>Real-world recreation</strong> of a famous place.</li>
<li><strong>Friends vs. creator</strong> on an asymmetric map.</li>
</ol>
{gallery(["race", "candyisle", "volcano", "hallowtown"])}
<h2>What the map needs</h2>
<ul><li>Big, readable moments for thumbnails and reactions.</li><li>Clear routes so viewers follow the action.</li><li>Plugins that run timers, rules and events.</li><li>Testing before you record.</li></ul>
<p>We build all of this: see <a href="/minecraft-youtube-video-maps">Minecraft maps for YouTube videos</a> and <a href="/creators">our creator offer</a> (50% off your first video).</p>
{cta("Turn your idea into a map", "Mention CREATOR50 in your ticket for 50% off your first video project.", "Claim 50% off")}
{related([("/minecraft-youtube-video-maps", "YouTube video maps", "How we build maps for creators."),
          ("/custom-minecraft-mods", "Custom mods", "OP items, mobs and bosses."),
          ("/portfolio", "Portfolio", "Maps we've built for creators.")])}
"""))

# ---------------------------------------------------------------- FOOTER LINKS
for h, ls in FOOT:
    if h == "Services":
        ls += [("/minecraft-server-builds", "Builds by server type"), ("/minecraft-smp-spawn", "SMP spawns"),
               ("/minecraft-youtube-video-maps", "YouTube video maps"), ("/minecraft-plugin-development", "Plugin development"),
               ("/custom-minecraft-mods", "Custom mods"), ("/minecraft-models-and-textures", "Models & textures"),
               ("/minecraft-terraforming", "Terraforming"), ("/minecraft-builds-for-brands", "Builds for brands")]
    if h == "Guides":
        ls.append(("/minecraft-youtube-video-ideas", "YouTube video ideas"))
    if h == "FWL Studios":
        ls.insert(1, ("/portfolio", "Portfolio"))
