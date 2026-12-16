from fwl import *

TRUST = """<div class="facts">
<div><b>32M+</b><span>combined subscribers of the creators we've built for</span></div>
<div><b>24h</b><span>free quote, then progress updates every 24 hours</span></div>
<div><b>16h</b><span>our fastest hub, designed and delivered</span></div>
<div><b>5000²</b><span>largest single map we've built for one video</span></div>
</div>"""

CLIENTS = "Eystreem, Forge Labs, Ryguyrocky, Papa Joel, Techy, SouKa, Talcado, Chiefxd, AWARIZ and Anna"

PAGES = []

# ---------------------------------------------------------------- HIRE
hire_faq = [
    ("How do I hire a Minecraft builder from FWL Studios?", "Open a ticket on the FWL Studios Discord and describe what you need. We do a free 15 to 30 minute kickoff call, send a written quote within 24 hours, and start after a 50% deposit. You get progress updates every 24 hours until delivery."),
    ("How much does it cost to hire a Minecraft builder?", "It depends on size, detail and deadline. Small single structures are cheap, a detailed server spawn or hub is a mid-size project, and full custom maps with plugins and models cost the most. FWL Studios quotes every project for free within 24 hours, so you know the exact price before paying anything."),
    ("Is it better to hire a build team or a freelancer on Fiverr?", "A single freelancer can be fine for a small build. For a spawn, hub or full map, a build team is usually safer: FWL Studios puts FWL Management on every ticket, gives 24-hour updates, refunds part of the price for every day it is late and includes 30 days of support."),
    ("Do you build for Java and Bedrock?", "Tell us your edition, version and how the build should be delivered (schematic, world file or directly on your server) in your ticket. We confirm what is possible before you pay."),
    ("Can you build directly on my server?", "Yes. Work done directly on a live server is paid 100% upfront; all other builds are 50% upfront and 50% on completion."),
    ("Do you sign NDAs?", "Yes. Tell us before work starts and we assign a builder who can sign one."),
    ("What if you miss the deadline?", "If we are late without a valid reason you are refunded 5% per day for the first 7 days, then 10% per day, up to 75% of the base price."),
]
PAGES.append(dict(
    slug="minecraft-builder-for-hire",
    title="Professional Minecraft Builder for Hire | FWL Studios Build Team",
    desc="Hire a professional Minecraft builder: custom spawns, hubs, lobbies and maps from a managed build team. Free quote in 24h, daily updates, deadline-protected.",
    h1="Professional Minecraft builder for hire", kicker="Minecraft build team for hire",
    lead="Hire FWL Studios to build your Minecraft spawn, hub, lobby or full custom map. You get a managed team instead of a single freelancer, a free quote within 24 hours and a deadline that is written down and protected.",
    hero_img="future", crumbs=[("Minecraft builder for hire", "/minecraft-builder-for-hire")], faqs=hire_faq,
    meta_line="Builders, developers and modellers in one team · Trusted by " + CLIENTS,
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>FWL Studios is a Minecraft build team you can hire for custom spawns, hubs, lobbies, maps, terraforming, plugins, mods, models and textures. Quotes are free and arrive within 24 hours, payment is 50% upfront and 50% on delivery, and every project has a written deadline with money back for every day it is late.</p></div>
{TRUST}
<h2>What you can hire us to build</h2>
<div class="cards">
<a class="card" href="/minecraft-spawn-builds"><h3>Spawns &amp; hubs</h3><p>The first thing every player sees. Built to make people stop and screenshot.</p></a>
<a class="card" href="/minecraft-lobby-builds"><h3>Lobbies</h3><p>Clean, easy-to-navigate lobbies for networks and minigame servers.</p></a>
<a class="card" href="/custom-minecraft-maps"><h3>Custom maps</h3><p>Adventure, survival, RPG and YouTube video maps up to 5000×5000 blocks.</p></a>
<a class="card" href="/custom-minecraft-maps#terraforming"><h3>Terraforming</h3><p>Mountains, biomes, caves and organics that feel alive.</p></a>
<a class="card" href="/creators"><h3>Video maps for creators</h3><p>Worlds built for the camera, with script, mods and plugins. 50% off your first video.</p></a>
<a class="card" href="/premade-minecraft-builds"><h3>Ready-made builds</h3><p>Need it today? Buy a premade build, or an exclusive one that is sold only once.</p></a>
</div>
<h2>Why hire a build team instead of a single builder</h2>
<p>Most people searching for a Minecraft builder end up on a freelance marketplace, pick the cheapest offer and hope for the best. That works for a small house. It goes wrong on bigger projects, because one person is doing design, building, terraforming and communication alone, and nobody checks the work.</p>
<p>At FWL Studios every ticket is overseen by <strong>FWL Management</strong>, not just the builder. That is what makes the guarantees below possible:</p>
<div class="tablewrap"><table>
<thead><tr><th></th><th>FWL Studios</th><th>Typical freelancer</th></tr></thead>
<tbody>
<tr><th>Oversight</th><td class="us">FWL Management on every ticket</td><td>Just you and one builder</td></tr>
<tr><th>Quote</th><td class="us">Free, within 24 hours</td><td>Days of back and forth</td></tr>
<tr><th>Updates</th><td class="us">Screenshots every 24 hours</td><td>When they remember</td></tr>
<tr><th>Payment</th><td class="us">50% upfront, 50% on completion</td><td>Often 100% upfront</td></tr>
<tr><th>Late delivery</th><td class="us">5–10% back per day late, up to 75%</td><td>Usually nothing</td></tr>
<tr><th>After delivery</th><td class="us">30 days of support</td><td>Gone once paid</td></tr>
<tr><th>Extras</th><td class="us">Plugins, mods, models, textures in-house</td><td>Builds only</td></tr>
</tbody></table></div>
<p>Comparing options? Read our honest breakdown of <a href="/fiverr-minecraft-builder-vs-build-team">Fiverr vs a Minecraft build team</a>.</p>
<h2>How hiring FWL Studios works</h2>
<ol>
<li><strong>Kickoff call (free, 15–30 min).</strong> Open a ticket on <a href="{DISCORD}">our Discord</a>. We go over your idea, size, style, edition and deadline, then send your free quote within 24 hours.</li>
<li><strong>Deposit.</strong> After the 50% deposit we start. We accept Visa, Mastercard, PayPal (Goods &amp; Services), Wise, Payoneer, wire transfer and crypto (BTC, ETH, USDT).</li>
<li><strong>We build, you watch.</strong> Progress screenshots every 24 hours in your private ticket. Ask for changes while we build; revisions are agreed before work starts.</li>
<li><strong>Handoff.</strong> You pay the remaining 50% and receive the finished build, explained and documented, plus 30 days of support.</li>
</ol>
<h2>Recent projects</h2>
<ul>
<li><strong>Star Wars hub</strong>: designed, built and delivered in 16 hours.</li>
<li><strong>City build for Forge Labs</strong>: a full city with interiors in 2 days.</li>
<li><strong>Candyland</strong>: a complete game with quests and minigames in 13 days.</li>
<li><strong>Mario World for SouKa</strong>: a 5000×5000 world for a single YouTube video.</li>
<li><strong>Pokémon Wars race</strong>: a three-part race map over 1000×1000 blocks.</li>
</ul>
{gallery(["medieval", "temple", "candyplaza", "kraken"])}
<h2>Before you hire: what to have ready</h2>
<p>You get a faster and more accurate quote if you bring: your edition and version (Java or Bedrock), the size or footprint in blocks, the theme with a few reference images, how you want the build delivered (schematic, world file or on your server), your deadline and a budget range. Not sure about some of it? That is what the free kickoff call is for. Our full checklist is in <a href="/how-to-hire-a-minecraft-builder">how to hire a Minecraft builder</a>.</p>
{cta()}
{related([("/minecraft-builder-cost", "How much does a Minecraft builder cost?", "Real price ranges and what drives them."),
          ("/premade-minecraft-builds", "Premade Minecraft builds", "Ready-made spawns, hubs and lobbies you can use today."),
          ("/exclusive-minecraft-builds", "Exclusive builds", "Finished builds sold to one buyer only.")])}
"""))

# ---------------------------------------------------------------- PREMADE
pre_faq = [
    ("What is a premade Minecraft build?", "A premade Minecraft build is a finished build, such as a spawn, hub, lobby or arena, that is already made and can be delivered right away, usually as a schematic or world file. It is the fastest and cheapest way to get a professional-looking build on your server."),
    ("What is the difference between a premade and an exclusive build?", "A premade build can be sold to more than one server. An exclusive build is sold only once: after you buy it, it is taken off sale and no other server can get it."),
    ("How fast do I get a premade build?", "Premade builds are already finished, so delivery is quick once payment is confirmed in your ticket."),
    ("Can you customise a premade build?", "Yes. We can change colours, signs, logos, portals and layout to fit your server. Ask in your ticket and we quote the changes."),
    ("How do I put a premade build on my server?", "Most premade builds are pasted with WorldEdit or FastAsyncWorldEdit from a schematic file. We explain the steps in our guide on how to paste a Minecraft schematic, and we can also paste it on your server for you."),
    ("Where can I see the available premade builds?", "The current catalogue with prices is in the builds channel of the FWL Studios Discord, because stock changes as builds are sold. Open a ticket and tell us what you need, and we will send the matching builds."),
]
PAGES.append(dict(
    slug="premade-minecraft-builds",
    title="Premade Minecraft Builds: Spawns, Hubs & Lobbies | FWL Studios",
    desc="Premade Minecraft builds from a professional build team: server spawns, hubs, lobbies and arenas ready to paste. Customisation and on-server setup available.",
    h1="Premade Minecraft builds", kicker="Ready-made builds for servers",
    lead="Professional spawns, hubs, lobbies and arenas that are already built, so your server can look finished today instead of in two weeks. Made by the same team that builds for creators with millions of subscribers.",
    hero_img="medieval", crumbs=[("Premade Minecraft builds", "/premade-minecraft-builds")], faqs=pre_faq,
    meta_line="Need something nobody else has? See exclusive builds, sold only once.",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>FWL Studios sells three kinds of Minecraft builds: <strong>premade builds</strong> (finished, fast and affordable, can be sold to more than one server), <strong>exclusive builds</strong> (finished, but sold to one buyer only) and <strong>custom builds</strong> (designed from scratch for you). All three come from the same professional build team.</p></div>
<p class="ctas"><a class="btn gold" href="/shop/">Browse the build shop</a><a class="btn line" href="/shop/category/spawn">Premade spawns</a></p>
<h2>Three ways to get a build</h2>
<div class="cards">
<div class="card"><span class="tag">Fastest</span><h3>Premade</h3><p>Finished build, ready to paste. Lowest price. Other servers can buy the same build.</p></div>
<a class="card" href="/exclusive-minecraft-builds"><span class="tag">One owner</span><h3>Exclusive</h3><p>Finished build sold only once. Fast like premade, unique like custom.</p></a>
<a class="card" href="/minecraft-builder-for-hire"><span class="tag">Made for you</span><h3>Custom</h3><p>Designed from scratch around your idea, theme and gameplay.</p></a>
</div>
<p>Not sure which one fits? Read <a href="/premade-vs-custom-minecraft-builds">premade vs custom vs exclusive Minecraft builds</a>.</p>
<h2>Types of premade builds</h2>
<ul>
<li><strong>Server spawns</strong> for survival, SMP, factions, skyblock, prison and RPG servers.</li>
<li><strong>Hubs and lobbies</strong> for networks and minigame servers, with clear paths to every game mode.</li>
<li><strong>Arenas</strong> for PvP, duels and minigames.</li>
<li><strong>Seasonal builds</strong> for Halloween, winter and events.</li>
<li><strong>Themed builds</strong>: medieval, futuristic, fantasy, jungle, candy and more.</li>
</ul>
<h2>Examples of our build quality</h2>
<p>These are builds from our portfolio. Ask in Discord which premade and exclusive builds are available right now.</p>
{gallery(["medieval", "future", "temple", "hallowtown", "candycastle", "wizard"])}
<h2>What you get with every premade build</h2>
<ul>
<li>The build delivered in a format that fits your server (schematic or world file).</li>
<li>Help pasting it, or we paste it on your server for you.</li>
<li>Optional customisation: your server name, logo, colours, portals and NPC spots.</li>
<li>A real team behind it: if something is wrong with the file, we fix it.</li>
</ul>
<h2>How to buy a premade build</h2>
<ol>
<li>Open a ticket on <a href="{DISCORD}">the FWL Studios Discord</a> and say which build you want, or what kind of build you are looking for.</li>
<li>We confirm availability, price and format.</li>
<li>Pay with card, PayPal, Wise, Payoneer, wire transfer or crypto.</li>
<li>Receive the build and paste it, or let us set it up on your server.</li>
</ol>
{cta("See the premade catalogue", "Open a ticket and tell us your server type and theme. We send you the builds that fit, with prices, within 24 hours.", "Browse builds on Discord")}
{related([("/exclusive-minecraft-builds", "Exclusive Minecraft builds", "Finished builds that only one server will ever own."),
          ("/how-to-paste-a-minecraft-schematic", "How to paste a Minecraft schematic", "Step-by-step WorldEdit and FAWE guide."),
          ("/minecraft-server-spawn-ideas", "Minecraft server spawn ideas", "What makes a spawn players remember.")])}
"""))

# ---------------------------------------------------------------- EXCLUSIVE
ex_faq = [
    ("What is an exclusive Minecraft build?", "An exclusive Minecraft build is a finished, professional build that is sold to only one buyer. After it is sold it is removed from sale, so no other server can use the same build."),
    ("Why buy an exclusive build instead of a premade one?", "A premade build is cheaper but other servers may have the same one. An exclusive build gives you a unique spawn or hub that players will only see on your server, without waiting for a custom build to be made."),
    ("Is an exclusive build cheaper than a custom build?", "Usually yes, and it is much faster, because the build is already finished. You get uniqueness without paying for design and building time from scratch."),
    ("Can an exclusive build be modified?", "Yes. We can add your branding, change colours and adjust the layout. Ask in your ticket and we quote the changes."),
    ("How do I know an exclusive build is still available?", "Exclusive builds are sold once and then removed. The current list is in the FWL Studios Discord; open a ticket and we confirm availability before you pay."),
]
PAGES.append(dict(
    slug="exclusive-minecraft-builds",
    title="Exclusive Minecraft Builds (Sold Only Once) | FWL Studios",
    desc="Exclusive Minecraft builds: finished professional spawns, hubs and lobbies sold to one buyer only, then removed from sale. Unique like custom, fast like premade.",
    h1="Exclusive Minecraft builds", kicker="Sold once. Owned by you.",
    lead="Finished, professional spawns, hubs and lobbies that we sell to one server only. Once yours, it is off the market for good. You get a unique build today, without waiting weeks for a custom one.",
    hero_img="temple", crumbs=[("Exclusive Minecraft builds", "/exclusive-minecraft-builds")], faqs=ex_faq,
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>An exclusive Minecraft build from FWL Studios is a finished build sold to <strong>one buyer only</strong>. After the sale it is removed from our catalogue, so your spawn or hub stays unique to your server. It sits between premade builds (cheap, shared) and custom builds (unique, but slower and more expensive).</p></div>
<p class="ctas"><a class="btn gold" href="/shop/">See exclusive builds in the shop</a></p>
<h2>Premade vs exclusive vs custom</h2>
<div class="tablewrap"><table>
<thead><tr><th></th><th>Premade</th><th>Exclusive</th><th>Custom</th></tr></thead>
<tbody>
<tr><th>Who else can have it</th><td>Other servers</td><td class="us">Nobody, sold once</td><td>Nobody</td></tr>
<tr><th>Delivery</th><td>Fast</td><td class="us">Fast, already finished</td><td>Days to weeks</td></tr>
<tr><th>Price</th><td>Lowest</td><td class="us">Middle</td><td>Highest</td></tr>
<tr><th>Designed around your idea</th><td>No</td><td>Can be adjusted</td><td>Yes</td></tr>
</tbody></table></div>
<h2>Who exclusive builds are for</h2>
<ul>
<li><strong>Servers launching soon</strong> that need a standout spawn now, not after a long custom build.</li>
<li><strong>Networks that care about brand</strong> and don't want players to see the same hub on another server.</li>
<li><strong>Owners who saw a build they love</strong> and want to own it outright.</li>
</ul>
<h2>From our portfolio</h2>
{gallery(["future", "kraken", "volcano", "candyplaza"])}
<h2>How buying an exclusive build works</h2>
<ol>
<li>Ask for the current exclusive list in a ticket on <a href="{DISCORD}">our Discord</a>.</li>
<li>We confirm the build is still unsold and reserve it for you while you decide.</li>
<li>After payment the build is removed from sale and delivered to you, with optional branding and setup on your server.</li>
</ol>
{cta("Claim an exclusive build", "Exclusive builds are sold once. Open a ticket to see what's still available before someone else takes it.", "See available exclusives")}
{related([("/premade-minecraft-builds", "Premade Minecraft builds", "The fastest and cheapest option."),
          ("/minecraft-builder-for-hire", "Hire a Minecraft builder", "A build designed from scratch for you."),
          ("/premade-vs-custom-minecraft-builds", "Premade vs custom vs exclusive", "Which one is right for your server?")])}
"""))

# ---------------------------------------------------------------- SPAWNS
sp_faq = [
    ("What makes a good Minecraft server spawn?", "A good spawn looks great in the first five seconds, shows players clearly where to go, runs smoothly on lower-end PCs and matches the theme of the server. It should have obvious paths to game modes, shops, rules and portals."),
    ("How big should a Minecraft spawn be?", "Most server spawns are between roughly 100×100 and 300×300 blocks. Bigger is not always better: players should reach every portal in a few seconds. We help you pick the right size on the kickoff call."),
    ("How long does a custom spawn take?", "Small hubs can be very fast: our Star Wars hub was designed and delivered in 16 hours. Large detailed spawns take longer. Your deadline is agreed in writing before we start."),
    ("Do you have premade spawns?", "Yes. If you need a spawn right away, ask for our premade or exclusive spawns."),
]
PAGES.append(dict(
    slug="minecraft-spawn-builds",
    title="Custom Minecraft Server Spawns & Hubs | FWL Studios",
    desc="Custom Minecraft server spawns and hubs for survival, SMP, RPG and network servers. Built by a professional team, free quote in 24 hours, deadline-protected.",
    h1="Custom Minecraft spawns &amp; hubs", kicker="First impressions that keep players",
    lead="Your spawn is the first thing every new player sees, and often the reason they stay. We build custom spawns and hubs that look incredible, guide players to the right place and fit your server's theme.",
    hero_img="medieval", crumbs=[("Services", "/minecraft-builder-for-hire"), ("Spawns & hubs", "/minecraft-spawn-builds")], faqs=sp_faq,
    nav_on="/minecraft-builder-for-hire",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>FWL Studios builds custom Minecraft spawns and hubs for survival, SMP, RPG, factions, skyblock and network servers. Every spawn is designed around your theme and player flow, with progress screenshots every 24 hours and a deadline protected by a per-day refund.</p></div>
<h2>Spawns we build</h2>
<ul>
<li><strong>Survival &amp; SMP spawns</strong> with shops, rules, crates and a clear exit to the wild.</li>
<li><strong>Network hubs</strong> with portals or NPCs to each game mode.</li>
<li><strong>RPG and fantasy spawns</strong> with quest givers, lore and set pieces.</li>
<li><strong>Seasonal spawns</strong> for Halloween, Christmas and events.</li>
</ul>
{gallery(["future", "medieval", "temple", "hallowtown"])}
<h2>What goes into a spawn that works</h2>
<p>A spawn has two jobs: impress in the first seconds, and get players to the right place without confusion. We plan sightlines so the main feature is visible on join, keep paths obvious, place portals and NPCs where players look, and keep entity and block counts sensible so the spawn runs well on weaker PCs. For more, read our <a href="/minecraft-server-spawn-ideas">Minecraft server spawn ideas</a>.</p>
<h2>Need it faster?</h2>
<p>Pick a finished spawn from our <a href="/premade-minecraft-builds">premade builds</a>, or get a unique one that is sold only once from our <a href="/exclusive-minecraft-builds">exclusive builds</a>.</p>
{cta()}
{related([("/minecraft-lobby-builds", "Minecraft lobbies", "Hubs for networks and minigame servers."),
          ("/minecraft-builder-cost", "What a spawn costs", "Price ranges and what drives them."),
          ("/how-to-hire-a-minecraft-builder", "How to hire a builder", "The checklist before you order.")])}
"""))

# ---------------------------------------------------------------- LOBBIES
lb_faq = [
    ("What is a Minecraft lobby?", "A Minecraft lobby is the area where players wait or choose a game on a network or minigame server. A good lobby makes every game mode easy to find and keeps players entertained while they wait."),
    ("Can you build lobbies with NPCs and portals?", "Yes. We plan where NPC selectors, portals, leaderboards and holograms go, and we can build the plugins and mechanics too."),
    ("Do you build minigame maps as well?", "Yes. Arenas, race tracks, parkour and full custom minigames with plugins, models and textures."),
]
PAGES.append(dict(
    slug="minecraft-lobby-builds",
    title="Custom Minecraft Lobby Builds for Networks & Minigames | FWL Studios",
    desc="Custom Minecraft lobbies and minigame hubs for server networks: clear navigation, NPC and portal layouts, leaderboards and parkour. Free quote in 24 hours.",
    h1="Minecraft lobby builds", kicker="For networks and minigame servers",
    lead="Clean, easy-to-navigate lobbies that send players straight into your games, plus the arenas, parkour and mechanics that keep them playing.",
    hero_img="temple", crumbs=[("Services", "/minecraft-builder-for-hire"), ("Lobbies", "/minecraft-lobby-builds")], faqs=lb_faq,
    nav_on="/minecraft-builder-for-hire",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>FWL Studios builds custom Minecraft lobbies for networks and minigame servers, including NPC and portal layouts, leaderboards, parkour and the minigame arenas themselves. Plugins, models and textures are made by the same team.</p></div>
<h2>What we include</h2>
<ul>
<li>A layout planned around your game modes, so players find every game in seconds.</li>
<li>Spots for NPC selectors, portals, holograms and leaderboards.</li>
<li>Waiting-area fun: parkour, small secrets, photo spots.</li>
<li>Optional plugins and mechanics from our development team.</li>
</ul>
{gallery(["candycastle", "race", "candyplaza", "temple"])}
<p>Looking for a finished lobby? See <a href="/premade-minecraft-builds">premade builds</a> and <a href="/exclusive-minecraft-builds">exclusive builds</a>.</p>
{cta()}
{related([("/minecraft-spawn-builds", "Spawns & hubs", "First impressions that keep players."),
          ("/custom-minecraft-maps", "Custom Minecraft maps", "Adventure, RPG and minigame maps."),
          ("/minecraft-builder-for-hire", "Hire a Minecraft builder", "How working with FWL Studios works.")])}
"""))

# ---------------------------------------------------------------- MAPS
mp_faq = [
    ("How big can a custom Minecraft map be?", "We have built single maps up to 5000×5000 blocks, including Mario World for SouKa, built for one YouTube video."),
    ("Can you make a Minecraft map for my YouTube video?", "Yes. We build video maps with the script, mods, plugins, models and textures included. Creators get 50% off their first video project with code CREATOR50."),
    ("Do you do terraforming?", "Yes. Mountains, rivers, caves, biomes and custom organics such as trees and rocks."),
    ("Can you add quests and minigames to a map?", "Yes. Our development team builds plugins and mods alongside the map, like the quests and minigames in our 13-day Candyland project."),
]
PAGES.append(dict(
    slug="custom-minecraft-maps",
    title="Custom Minecraft Maps: Adventure, RPG & Video Maps | FWL Studios",
    desc="Custom Minecraft maps up to 5000×5000: adventure, RPG, survival, minigame and YouTube video maps with terraforming, plugins, mods and models. Free quote in 24h.",
    h1="Custom Minecraft maps", kicker="Worlds built from scratch",
    lead="Adventure, RPG, survival, minigame and YouTube video maps, with terraforming, custom organics, plugins, mods and models, all from one team.",
    hero_img="volcano", crumbs=[("Services", "/minecraft-builder-for-hire"), ("Custom maps", "/custom-minecraft-maps")], faqs=mp_faq,
    nav_on="/minecraft-builder-for-hire",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>FWL Studios builds custom Minecraft maps up to 5000×5000 blocks: adventure, RPG, survival, minigame and YouTube video maps. Terraforming, plugins, mods, custom models and textures are made in-house, so one team delivers the whole world.</p></div>
<h2>Maps we build</h2>
<ul>
<li><strong>Adventure &amp; RPG maps</strong> with quests, dungeons and story set pieces.</li>
<li><strong>YouTube video maps</strong> designed for the camera. See <a href="/creators">FWL for creators</a>.</li>
<li><strong>Survival worlds</strong> with custom terrain and biomes.</li>
<li><strong>Minigame and race maps</strong>, like our three-part Pokémon Wars race over 1000×1000.</li>
<li><strong>Realistic cities and towns</strong>, like our full city with interiors for Forge Labs, built in 2 days.</li>
</ul>
<h2 id="terraforming">Terraforming &amp; organics</h2>
<p>Mountains, cliffs, rivers, caves and biomes shaped by hand, plus custom trees, rocks and creatures that make a world feel alive instead of generated.</p>
{gallery(["volcano", "valley", "kraken", "race", "candyisle", "construct"])}
{cta()}
{related([("/creators", "Maps for YouTubers", "50% off your first video project."),
          ("/minecraft-builder-cost", "What a custom map costs", "Price ranges and what drives them."),
          ("/minecraft-builder-for-hire", "Hire a Minecraft builder", "How working with us works.")])}
"""))
