from fwl import *

G = []
GUIDE_CRUMB = ("Guides", "/guides")

# ---------------------------------------------------------------- COST
cost_faq = [
    ("How much does a Minecraft builder cost?", "At the time of writing, small single builds from freelancers commonly cost from about $5 to $50, detailed server spawns and hubs usually cost from around a hundred to several hundred dollars, and large custom maps with plugins and models can cost thousands. Very large professional projects that take months can cost tens of thousands."),
    ("Why do Minecraft build prices vary so much?", "Price depends on size, detail, style, deadline and what else is included, such as terraforming, interiors, plugins, models and textures. Who does the work also matters: a single freelancer costs less than a managed team with guarantees."),
    ("Is a premade build cheaper than a custom build?", "Yes. A premade build is already finished, so you only pay a share of the work. An exclusive build costs more than premade but less than custom, because it is sold to one buyer only."),
    ("How do I get an exact price from FWL Studios?", "Open a ticket on the FWL Studios Discord with your idea, size and deadline. You get a free quote within 24 hours."),
]
G.append(dict(
    slug="minecraft-builder-cost", kind="article",
    title="How Much Does a Minecraft Builder Cost? (2026 Price Guide)",
    desc="How much it costs to hire a Minecraft builder in 2026: typical price ranges for small builds, spawns, hubs and full custom maps, and what drives the price.",
    h1="How much does a Minecraft builder cost?", kicker="2026 price guide",
    lead="Real price ranges for hiring a Minecraft builder, from a small build to a full custom map, plus what pushes the price up or down and how to avoid paying twice.",
    hero_img="construct", crumbs=[GUIDE_CRUMB, ("Minecraft builder cost", "/minecraft-builder-cost")], faqs=cost_faq, nav_on="/guides",
    meta_line="By the FWL Studios build team · Updated December 2026",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>Hiring a Minecraft builder costs anything from <strong>about $5–$50 for a small build</strong> on a freelance marketplace, to <strong>a few hundred dollars for a detailed spawn or hub</strong>, to <strong>thousands for a full custom map</strong> with terraforming, plugins and models. The cheapest way to get a professional look is a premade build; the safest way to get something unique is a managed build team with a written deadline.</p></div>
<div class="toc"><b>In this guide</b><ol><li><a href="#ranges">Typical price ranges</a></li><li><a href="#drivers">What drives the price</a></li><li><a href="#options">Premade, exclusive or custom</a></li><li><a href="#cheap">The real cost of going cheap</a></li><li><a href="#quote">How to get an accurate quote</a></li></ol></div>
<h2 id="ranges">Typical price ranges</h2>
<p>These ranges are what you will typically see across freelance marketplaces, build stores and build teams at the time of writing. They are a guide, not a price list.</p>
<div class="tablewrap"><table>
<thead><tr><th>What you're buying</th><th>Typical range</th><th>Typical time</th></tr></thead>
<tbody>
<tr><th>Small build (house, shop, gate, ~25×25)</th><td>~$5–$50</td><td>1–3 days</td></tr>
<tr><th>Premade spawn or hub (non-exclusive)</th><td>~$5–$50</td><td>Instant</td></tr>
<tr><th>Exclusive premade build</th><td>More than premade, less than custom</td><td>Fast</td></tr>
<tr><th>Custom server spawn or hub</th><td>~$100–$800+</td><td>Days to 2 weeks</td></tr>
<tr><th>Custom lobby with minigame arenas</th><td>Hundreds to low thousands</td><td>1–3 weeks</td></tr>
<tr><th>Full custom map with plugins and models</th><td>Thousands</td><td>Weeks</td></tr>
<tr><th>Large professional projects (months)</th><td>Tens of thousands</td><td>Months</td></tr>
</tbody></table></div>
<h2 id="drivers">What drives the price</h2>
<ul>
<li><strong>Size.</strong> A 100×100 spawn and a 1000×1000 map are different jobs.</li>
<li><strong>Detail.</strong> Organics, interiors, custom trees and terrain take most of the time.</li>
<li><strong>Style.</strong> Realistic and highly themed builds need more design work.</li>
<li><strong>Deadline.</strong> Rush jobs need more builders at once.</li>
<li><strong>Extras.</strong> Plugins, mods, custom models and textures are separate skills.</li>
<li><strong>Who builds it.</strong> One freelancer costs less than a team with management, guarantees and support.</li>
</ul>
<h2 id="options">Premade, exclusive or custom</h2>
<p>If your budget is tight, a <a href="/premade-minecraft-builds">premade build</a> gives you a professional look for a fraction of the price. If you want something no other server has but can't wait, an <a href="/exclusive-minecraft-builds">exclusive build</a> (sold only once) is the middle ground. If the build is core to your server's identity, <a href="/minecraft-builder-for-hire">hire a builder</a> for a custom one. More in <a href="/premade-vs-custom-minecraft-builds">premade vs custom vs exclusive</a>.</p>
<h2 id="cheap">The real cost of going cheap</h2>
<p>The most expensive build is the one you pay for twice. Common problems with the cheapest offers: missed deadlines with no compensation, 100% upfront payment, builders who disappear after payment, and no fixes after delivery. Before you pay, ask: Is the deadline written down? What happens if it's late? Do I pay everything upfront? Is there support after delivery?</p>
<p>At FWL Studios the answers are fixed: deadline agreed in your ticket, 5% back per day late for the first 7 days and 10% after (up to 75%), 50% upfront and 50% on completion, and 30 days of support.</p>
<h2 id="quote">How to get an accurate quote</h2>
<p>Send the builder your edition and version, the size, your theme with reference images, the delivery format, the deadline and your budget range. The more you share, the more accurate the quote. Our full checklist: <a href="/how-to-hire-a-minecraft-builder">how to hire a Minecraft builder</a>.</p>
{cta("Get your exact price", "Tell us your idea and budget on Discord and get a free, honest quote within 24 hours.")}
{related([("/fiverr-minecraft-builder-vs-build-team", "Fiverr vs a build team", "Where each option makes sense."),
          ("/how-to-hire-a-minecraft-builder", "How to hire a Minecraft builder", "The checklist before you order."),
          ("/premade-minecraft-builds", "Premade builds", "The budget-friendly option.")])}
"""))

# ---------------------------------------------------------------- FIVERR
fv_faq = [
    ("Is Fiverr good for hiring a Minecraft builder?", "Fiverr can work well for small, simple builds where a low price matters most and the risk is low. For spawns, hubs and full maps, many server owners prefer a build team, because of management oversight, written deadlines and support after delivery."),
    ("Why is a build team more expensive than Fiverr?", "A team pays for design, several specialists, management and guarantees such as deadline refunds and support. On a big project these usually save money by avoiding delays and rework."),
    ("Can I buy a professional build cheaply without Fiverr?", "Yes. Premade builds from a build team are often in the same price range as cheap custom gigs, but they are already finished and you can see exactly what you get."),
]
G.append(dict(
    slug="fiverr-minecraft-builder-vs-build-team", kind="article",
    title="Fiverr Minecraft Builder vs a Build Team: Which Should You Hire?",
    desc="Fiverr Minecraft builders vs a professional build team: price, risk, deadlines, quality and support compared, and when each option makes sense.",
    h1="Fiverr Minecraft builder vs a build team", kicker="Honest comparison",
    lead="Freelance marketplaces are the first place most people look for a Minecraft builder. Here is when that is the right call, and when a build team saves you money and stress.",
    hero_img="valley", crumbs=[GUIDE_CRUMB, ("Fiverr vs build team", "/fiverr-minecraft-builder-vs-build-team")], faqs=fv_faq, nav_on="/guides",
    meta_line="By the FWL Studios build team · Updated December 2026 · We are a build team, so read with that in mind.",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>Hire a freelancer on Fiverr for <strong>small, low-risk builds</strong> where price matters most. Hire a <strong>build team</strong> for spawns, hubs, lobbies and maps, where a missed deadline, a builder who disappears or no support after delivery costs more than the price difference. If budget is the issue, a premade build from a team is often the best of both.</p></div>
<h2>Side-by-side</h2>
<div class="tablewrap"><table>
<thead><tr><th></th><th>Freelancer on a marketplace</th><th>Build team (e.g. FWL Studios)</th></tr></thead>
<tbody>
<tr><th>Price</th><td>Lowest entry prices</td><td>Higher for custom; premade builds are budget-friendly</td></tr>
<tr><th>Who does the work</th><td>One person</td><td class="us">Builders, terraformers, developers, modellers</td></tr>
<tr><th>Quality control</th><td>Depends on the seller</td><td class="us">FWL Management checks every ticket</td></tr>
<tr><th>Deadline</th><td>Varies</td><td class="us">Written; refund for every day late</td></tr>
<tr><th>Payment</th><td>Usually full price upfront through the platform</td><td class="us">50% upfront, 50% on completion</td></tr>
<tr><th>Updates</th><td>Varies</td><td class="us">Every 24 hours</td></tr>
<tr><th>Support after delivery</th><td>Rarely</td><td class="us">30 days included</td></tr>
<tr><th>Plugins, mods, models</th><td>Find another freelancer</td><td class="us">Same team, same ticket</td></tr>
</tbody></table></div>
<h2>When a freelancer is the right choice</h2>
<ul><li>A single small structure for a personal world.</li><li>You have a tight budget and can tolerate delays.</li><li>You can judge build quality yourself and manage the project.</li></ul>
<h2>When a build team is the right choice</h2>
<ul><li>The build is the first thing your players see (spawn, hub, lobby).</li><li>You have a launch date or a video upload date.</li><li>You need building plus plugins, mods or models.</li><li>You don't want to manage a builder yourself.</li></ul>
<h2>The middle ground: premade and exclusive builds</h2>
<p>If you were going to Fiverr because of price, look at <a href="/premade-minecraft-builds">premade builds</a> first: professional quality, finished already, and you see exactly what you get before paying. If you want it to be unique, an <a href="/exclusive-minecraft-builds">exclusive build</a> is sold to one server only.</p>
{cta()}
{related([("/minecraft-builder-cost", "How much a builder costs", "Price ranges for every kind of build."),
          ("/best-minecraft-build-teams", "Best Minecraft build teams", "Studios and marketplaces compared."),
          ("/minecraft-builder-for-hire", "Hire FWL Studios", "How working with us works.")])}
"""))

# ---------------------------------------------------------------- PREMADE VS CUSTOM
pv_faq = [
    ("Should I buy a premade build or order a custom one?", "Buy premade if you need a professional build quickly and cheaply and don't mind that other servers may have it. Choose exclusive if you want a unique build fast. Order custom if the build must match a specific idea or gameplay."),
    ("What does exclusive mean for Minecraft builds?", "An exclusive build is sold to one buyer only and then removed from sale, so no other server can use it."),
    ("Can a premade build be customised?", "Usually yes. Colours, signs, logos, portals and small layout changes are common requests."),
]
G.append(dict(
    slug="premade-vs-custom-minecraft-builds", kind="article",
    title="Premade vs Custom vs Exclusive Minecraft Builds: Which to Choose",
    desc="Premade, exclusive or custom Minecraft builds? Price, speed and uniqueness compared, with a simple way to pick the right one for your server.",
    h1="Premade vs custom vs exclusive Minecraft builds", kicker="Buying guide",
    lead="Three ways to get a professional build on your server. Here's how they differ in price, speed and uniqueness, and how to pick.",
    hero_img="candyplaza", crumbs=[GUIDE_CRUMB, ("Premade vs custom", "/premade-vs-custom-minecraft-builds")], faqs=pv_faq, nav_on="/guides",
    meta_line="By the FWL Studios build team · Updated December 2026",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p><strong>Premade</strong> = cheapest and fastest, but shared with other servers. <strong>Exclusive</strong> = finished and fast, but sold to only one buyer. <strong>Custom</strong> = designed from scratch for your idea, the most unique and the most expensive. FWL Studios offers all three.</p></div>
<div class="tablewrap"><table>
<thead><tr><th></th><th>Premade</th><th>Exclusive</th><th>Custom</th></tr></thead>
<tbody>
<tr><th>Price</th><td>$</td><td>$$</td><td>$$$</td></tr>
<tr><th>Speed</th><td>Instant</td><td>Instant</td><td>Days to weeks</td></tr>
<tr><th>Unique to your server</th><td>No</td><td>Yes</td><td>Yes</td></tr>
<tr><th>Built around your idea</th><td>No</td><td>Partly (edits)</td><td>Fully</td></tr>
<tr><th>Best for</th><td>New and budget servers</td><td>Launching soon, brand-conscious</td><td>Established servers, creators</td></tr>
</tbody></table></div>
<h2>Pick in 30 seconds</h2>
<ol>
<li>Do you need it this week? If yes: premade or exclusive.</li>
<li>Would it bother you to see the same build on another server? If yes: exclusive or custom.</li>
<li>Does the build need to match specific gameplay, lore or a video idea? If yes: custom.</li>
</ol>
{gallery(["medieval", "future"])}
<p>Next step: browse <a href="/premade-minecraft-builds">premade builds</a>, check <a href="/exclusive-minecraft-builds">exclusive builds</a>, or <a href="/minecraft-builder-for-hire">hire a builder</a> for a custom one.</p>
{cta()}
{related([("/minecraft-builder-cost", "Minecraft builder cost", "What each option costs."),
          ("/how-to-paste-a-minecraft-schematic", "How to paste a schematic", "Get a premade build onto your server."),
          ("/minecraft-server-spawn-ideas", "Spawn ideas", "What makes a spawn memorable.")])}
"""))

# ---------------------------------------------------------------- HOW TO HIRE
hh_faq = [
    ("Where can I hire a Minecraft builder?", "On freelance marketplaces such as Fiverr, on Minecraft communities such as BuiltByBit and Reddit's r/MCbuildersforhire, or directly from build teams such as FWL Studios. Marketplaces are cheapest for small builds; build teams are safer for spawns, hubs and maps."),
    ("What should I send a Minecraft builder before they quote?", "Your edition and version, the size, the theme with reference images, the delivery format, your deadline and your budget range."),
    ("How do I avoid getting scammed when hiring a Minecraft builder?", "Avoid paying 100% upfront for custom work, get the deadline and revisions in writing, ask for progress screenshots, check real past work and use a payment method with buyer protection."),
]
G.append(dict(
    slug="how-to-hire-a-minecraft-builder", kind="article",
    title="How to Hire a Minecraft Builder (Checklist + Red Flags)",
    desc="How to hire a Minecraft builder step by step: where to find builders, what to send for an accurate quote, red flags to avoid and questions to ask before paying.",
    h1="How to hire a Minecraft builder", kicker="Step-by-step checklist",
    lead="Everything to prepare, ask and check before you pay someone to build your spawn, hub or map, so you get what you imagined, on time.",
    hero_img="barn", crumbs=[GUIDE_CRUMB, ("How to hire a builder", "/how-to-hire-a-minecraft-builder")], faqs=hh_faq, nav_on="/guides",
    meta_line="By the FWL Studios build team · Updated December 2026",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>Decide what you need (premade, exclusive or custom), prepare a short brief with edition, size, theme, references, delivery format, deadline and budget, compare a few builders' real past work, and only start with someone who puts the deadline in writing and doesn't ask for 100% upfront on custom work.</p></div>
<h2>Step 1: Decide what you actually need</h2>
<p>If you need it fast or cheap, a <a href="/premade-minecraft-builds">premade build</a> may be all you need. If it must be unique but fast, look at <a href="/exclusive-minecraft-builds">exclusive builds</a>. Otherwise you need a custom build.</p>
<h2>Step 2: Write a short brief</h2>
<ul>
<li><strong>Edition and version:</strong> Java or Bedrock, and the exact version.</li>
<li><strong>Size:</strong> the footprint in blocks (e.g. 150×150) or "small/medium/large".</li>
<li><strong>Theme and references:</strong> 3–5 images of builds you like.</li>
<li><strong>Function:</strong> what players need to find (portals, shops, NPCs, rules).</li>
<li><strong>Delivery:</strong> schematic, world file, or built on your server.</li>
<li><strong>Deadline and budget range.</strong></li>
</ul>
<h2>Step 3: Find and compare builders</h2>
<p>Options are freelance marketplaces, Minecraft communities and build teams. Compare real portfolios, not just thumbnails, and ask who else they have built for. See <a href="/best-minecraft-build-teams">best Minecraft build teams</a> and <a href="/fiverr-minecraft-builder-vs-build-team">Fiverr vs a build team</a>.</p>
<h2>Step 4: Ask these questions before paying</h2>
<ol>
<li>Is the deadline written down, and what happens if it's missed?</li>
<li>How much is paid upfront?</li>
<li>How often will I see progress?</li>
<li>How many revisions are included?</li>
<li>Is there support after delivery?</li>
<li>Can you sign an NDA if needed?</li>
</ol>
<h2>Red flags</h2>
<ul><li>100% upfront for a large custom build.</li><li>No written deadline or scope.</li><li>A portfolio that can't be verified.</li><li>No progress screenshots until the end.</li><li>Payment only through methods without buyer protection.</li></ul>
<h2>How FWL Studios answers those questions</h2>
<p>Deadline in your ticket with 5% back per late day (10% after day 7, up to 75%). 50% upfront, 50% on completion. Screenshots every 24 hours. Revisions agreed before work starts. 30 days of support. NDA available. Every ticket logged and overseen by FWL Management.</p>
{cta("Send us your brief", "Paste your brief into a ticket on our Discord and get a free quote within 24 hours.")}
{related([("/minecraft-builder-cost", "Minecraft builder cost", "Price ranges and what drives them."),
          ("/minecraft-builder-for-hire", "Hire FWL Studios", "Our process and guarantees."),
          ("/premade-vs-custom-minecraft-builds", "Premade vs custom", "Pick the right type of build.")])}
"""))

# ---------------------------------------------------------------- BEST TEAMS
bt_faq = [
    ("What are the best Minecraft build teams?", "Well-known Minecraft build teams and studios include TeamVisionary, Varuna, BlockWorks, Netherix Studios and FWL Studios. Which is best depends on your project: marketplace-scale studios suit huge projects, while teams like FWL Studios focus on server spawns, hubs, lobbies, premade and exclusive builds and YouTube video maps."),
    ("Where can I buy premade Minecraft builds?", "Build stores and marketplaces such as BuiltByBit, Netherix Studios, the Varuna Store and BreadBuilds sell premade builds, and FWL Studios sells premade and exclusive builds through its Discord."),
    ("Which Minecraft build team is best for YouTubers?", "FWL Studios focuses on video maps for creators, with the script, mods, plugins, models and textures included, and has built for creators such as Eystreem, Forge Labs, Ryguyrocky, Papa Joel and SouKa."),
]
G.append(dict(
    slug="best-minecraft-build-teams", kind="article",
    title="Best Minecraft Build Teams & Where to Hire Builders (2026)",
    desc="The best Minecraft build teams, studios and marketplaces in 2026, what each is best for, and how to choose the right one for your server or video.",
    h1="Best Minecraft build teams in 2026", kicker="Studios and marketplaces compared",
    lead="A practical overview of where to get Minecraft builds made, from large studios to marketplaces, and what each one is best for. Written by FWL Studios, so we've been clear about where we fit.",
    hero_img="kraken", crumbs=[GUIDE_CRUMB, ("Best Minecraft build teams", "/best-minecraft-build-teams")], faqs=bt_faq, nav_on="/guides",
    meta_line="By the FWL Studios build team · Updated December 2026 · Disclosure: we are one of the teams listed.",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>For very large and official-scale projects, established studios like <strong>TeamVisionary</strong>, <strong>Varuna</strong> and <strong>BlockWorks</strong> are well known. For server spawns, hubs, lobbies, <strong>premade and exclusive builds</strong> and <strong>YouTube video maps</strong> with a written deadline and daily updates, <strong>FWL Studios</strong> is built for exactly that. For the lowest prices on small builds, marketplaces such as <strong>BuiltByBit</strong> and <strong>Fiverr</strong> are the usual choice.</p></div>
<h2>Build teams and studios</h2>
<h3>FWL Studios</h3>
<p>Best for: server spawns, hubs and lobbies; premade builds; exclusive builds sold only once; video maps for YouTube, TikTok and Twitch creators. Builders, developers and modellers in one team, with FWL Management on every ticket, free quotes in 24 hours, updates every 24 hours, a per-day refund for late delivery and 30 days of support. Has built for creators including Eystreem, Forge Labs, Ryguyrocky, Papa Joel, Techy and SouKa. <a href="/minecraft-builder-for-hire">How hiring FWL works</a>.</p>
<h3>TeamVisionary</h3>
<p>Best for: large-scale projects and Minecraft Marketplace content. A long-established build and content team that works with Mojang and Microsoft on Marketplace content.</p>
<h3>Varuna</h3>
<p>Best for: professional builds and maps for brands and education. A design studio founded in 2016 that uses Minecraft for education, marketing and entertainment, with its own build store.</p>
<h3>BlockWorks</h3>
<p>Best for: large commissioned projects for brands and organisations. One of the best-known professional Minecraft studios.</p>
<h3>Netherix Studios</h3>
<p>Best for: custom maps plus an instant-download premade build store, along with server setup services.</p>
<h2>Marketplaces and stores</h2>
<ul>
<li><strong>BuiltByBit</strong>: a large Minecraft marketplace with premade builds, schematics and freelance builders. Wide price range.</li>
<li><strong>Fiverr</strong>: individual freelance builders; cheapest entry prices, quality varies by seller.</li>
<li><strong>Build stores</strong> such as BreadBuilds, the Varuna Store and MCModels sell premade schematics.</li>
</ul>
<h2>How to choose</h2>
<div class="tablewrap"><table>
<thead><tr><th>You need…</th><th>Look at</th></tr></thead>
<tbody>
<tr><th>A spawn or hub with a deadline you can trust</th><td class="us">FWL Studios</td></tr>
<tr><th>A professional build today</th><td class="us">FWL premade or exclusive builds, build stores</td></tr>
<tr><th>A map for a YouTube video</th><td class="us">FWL Studios for creators</td></tr>
<tr><th>A massive branded or official project</th><td>Large studios</td></tr>
<tr><th>The lowest price on a small build</th><td>Marketplaces</td></tr>
</tbody></table></div>
{cta()}
{related([("/fiverr-minecraft-builder-vs-build-team", "Fiverr vs a build team", "Where each option makes sense."),
          ("/how-to-hire-a-minecraft-builder", "How to hire a builder", "Checklist and red flags."),
          ("/creators", "FWL for creators", "50% off your first video project.")])}
"""))

# ---------------------------------------------------------------- PASTE SCHEMATIC
ps_faq = [
    ("How do I paste a schematic in Minecraft?", "Put the .schem or .schematic file in your WorldEdit schematics folder, stand where you want the build, then run //schem load <name> and //paste. Use //paste -a to skip air blocks and //undo if it lands in the wrong place."),
    ("Where is the WorldEdit schematics folder?", "On a Paper or Spigot server it is plugins/WorldEdit/schematics (or plugins/FastAsyncWorldEdit/schematics for FAWE). In singleplayer with the WorldEdit mod it is config/worldedit/schematics."),
    ("Why does my schematic paste in the wrong place?", "WorldEdit pastes relative to where you stood when the schematic was copied. Use //schem load, then stand where you want the copy origin, or rotate with //rotate before pasting."),
    ("Should I use WorldEdit or FastAsyncWorldEdit?", "For large builds such as spawns and maps, FastAsyncWorldEdit (FAWE) is much faster and less likely to lag or crash the server. The commands are the same."),
]
G.append(dict(
    slug="how-to-paste-a-minecraft-schematic", kind="article",
    title="How to Paste a Minecraft Schematic with WorldEdit (2026 Guide)",
    desc="How to paste a Minecraft schematic on your server or world with WorldEdit or FAWE: where to put the file, the exact commands, rotating, and fixing common problems.",
    h1="How to paste a Minecraft schematic", kicker="WorldEdit &amp; FAWE guide",
    lead="Bought a premade spawn or hub? Here is exactly how to get the schematic file onto your server and into your world, step by step.",
    hero_img="future", crumbs=[GUIDE_CRUMB, ("Paste a schematic", "/how-to-paste-a-minecraft-schematic")], faqs=ps_faq, nav_on="/guides",
    meta_line="By the FWL Studios build team · Updated December 2026",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>Upload the <code>.schem</code> file to <code>plugins/WorldEdit/schematics/</code> (or <code>plugins/FastAsyncWorldEdit/schematics/</code>), stand where you want the build, then run <code>//schem load filename</code> followed by <code>//paste -a</code>. Use <code>//undo</code> if it's in the wrong spot.</p></div>
<h2>What you need</h2>
<ul><li>WorldEdit or, for big builds, FastAsyncWorldEdit (FAWE) installed on your server.</li><li>Operator rights or the WorldEdit permissions.</li><li>The schematic file (<code>.schem</code> or older <code>.schematic</code>).</li><li>A backup of your world. Always.</li></ul>
<h2>Step by step</h2>
<ol>
<li><strong>Upload the file</strong> to <code>plugins/WorldEdit/schematics/</code> using your host's file manager or SFTP. For FAWE use <code>plugins/FastAsyncWorldEdit/schematics/</code>. In singleplayer with the mod: <code>config/worldedit/schematics/</code>.</li>
<li><strong>Check it's there:</strong> run <code>//schem list</code>.</li>
<li><strong>Load it:</strong> <code>//schem load spawn</code> (use the file name without the extension).</li>
<li><strong>Rotate if needed:</strong> <code>//rotate 90</code>, <code>//rotate 180</code> or <code>//rotate 270</code>.</li>
<li><strong>Go to the spot</strong> where you want the build and stand still.</li>
<li><strong>Paste:</strong> <code>//paste -a</code> pastes without air blocks so existing terrain isn't wiped; plain <code>//paste</code> includes air. Add <code>-e</code> to include entities.</li>
<li><strong>Wrong spot?</strong> Run <code>//undo</code> and try again.</li>
<li><strong>Set the spawn point:</strong> <code>/setworldspawn</code>, or your spawn plugin's command.</li>
</ol>
<h2>Common problems</h2>
<ul>
<li><strong>"Schematic not found":</strong> wrong folder, or you typed the extension. Run <code>//schem list</code>.</li>
<li><strong>Server lags or crashes:</strong> use FAWE for large builds and paste when few players are online.</li>
<li><strong>Missing blocks:</strong> the schematic was made in a newer version than your server. Ask the seller for a compatible version.</li>
<li><strong>Build is offset:</strong> the paste is relative to where the original was copied from. Undo, move and paste again.</li>
</ul>
<p>Don't want to do it yourself? Every <a href="/premade-minecraft-builds">FWL premade build</a> can be set up on your server by our team.</p>
{cta("Want us to set it up?", "Buy a premade or exclusive build and we can paste and configure it on your server for you.", "Ask on Discord")}
{related([("/premade-minecraft-builds", "Premade Minecraft builds", "Ready-made spawns, hubs and lobbies."),
          ("/exclusive-minecraft-builds", "Exclusive builds", "Sold to one server only."),
          ("/minecraft-server-spawn-ideas", "Spawn ideas", "Make your spawn memorable.")])}
"""))

# ---------------------------------------------------------------- SPAWN IDEAS
si_faq = [
    ("What should a Minecraft server spawn have?", "A clear focal point visible on join, obvious paths to game modes or the wild, rules and info boards, shops or crates if your server uses them, and enough space for players to gather without lag."),
    ("What are good Minecraft spawn themes?", "Popular themes include medieval villages, futuristic cities, fantasy and wizard realms, jungle temples, floating islands, underwater reefs and seasonal themes such as Halloween and winter."),
    ("How do I make my spawn run smoothly?", "Limit entities, armor stands and heavy redstone, avoid huge numbers of light sources and particle effects, and keep the build compact so it loads quickly."),
]
G.append(dict(
    slug="minecraft-server-spawn-ideas", kind="article",
    title="Minecraft Server Spawn Ideas: 12 Themes + Design Tips (2026)",
    desc="Minecraft server spawn ideas and design tips: 12 themes that work, what every spawn needs, and how to make players stay on your server after the first five seconds.",
    h1="Minecraft server spawn ideas", kicker="Themes and design tips",
    lead="Twelve spawn themes that work, the layout rules behind every good spawn, and the mistakes that make new players log off.",
    hero_img="wizard", crumbs=[GUIDE_CRUMB, ("Server spawn ideas", "/minecraft-server-spawn-ideas")], faqs=si_faq, nav_on="/guides",
    meta_line="By the FWL Studios build team · Updated December 2026",
    body=f"""
<div class="answer"><span class="k">Short answer</span><p>A great Minecraft spawn has one big focal point players see on join, obvious paths to everything they need, a theme that matches the server, and a compact layout that runs smoothly. Strong themes include medieval villages, futuristic cities, wizard realms, jungle temples and seasonal builds.</p></div>
<h2>12 spawn themes that work</h2>
<ol>
<li><strong>Medieval village square</strong> with banners and a castle backdrop.</li>
<li><strong>Futuristic city</strong> with glass towers and glowing water.</li>
<li><strong>Wizard's hollow</strong> with giant mushrooms and magic ground.</li>
<li><strong>Jungle temple</strong> with pagodas and a towering statue.</li>
<li><strong>Floating islands</strong> connected by bridges.</li>
<li><strong>Underwater reef</strong> around a giant creature or shipwreck.</li>
<li><strong>Volcano base</strong> with lava falls and dark rock.</li>
<li><strong>Candy world</strong> for younger or casual servers.</li>
<li><strong>Halloween town</strong> for October events.</li>
<li><strong>Winter village</strong> for the holidays.</li>
<li><strong>Realistic town</strong> for roleplay servers.</li>
<li><strong>Ancient ruins</strong> for survival and RPG.</li>
</ol>
{gallery(["medieval", "future", "wizard", "temple", "kraken", "hallowtown"])}
<h2>Design rules every spawn should follow</h2>
<ul>
<li><strong>One focal point</strong> in the first view: a statue, tower or creature.</li>
<li><strong>Paths you can't miss</strong> to portals, NPCs, shops and the wild.</li>
<li><strong>Info where players look:</strong> rules, Discord and store near the spawn point.</li>
<li><strong>Performance:</strong> few entities, sensible lighting, compact footprint.</li>
<li><strong>Theme consistency</strong> with your server's name, logo and game modes.</li>
</ul>
<h2>Get one built, or buy one ready</h2>
<p>We build <a href="/minecraft-spawn-builds">custom spawns and hubs</a>, and sell <a href="/premade-minecraft-builds">premade</a> and <a href="/exclusive-minecraft-builds">exclusive</a> spawns you can use today.</p>
{cta()}
{related([("/minecraft-spawn-builds", "Custom spawns & hubs", "Have FWL build yours."),
          ("/how-to-paste-a-minecraft-schematic", "Paste a schematic", "Install a premade spawn."),
          ("/minecraft-builder-cost", "What a spawn costs", "Price ranges explained.")])}
"""))
