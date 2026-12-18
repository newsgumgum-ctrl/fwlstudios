// FWL Studios Shop — front-end (accounts, shop, cart, PayPal checkout, seller dashboard, admin panel)
const CFG = window.FWL_SHOP || {};
const SITE = location.origin;
const PAGE = document.body.dataset.page || "";
const CONFIGURED = !!(CFG.supabaseUrl && CFG.supabaseAnonKey);
// Supabase is only downloaded once it is configured, so the shop works (catalogue, filters, cart) without it.
const { createClient } = CONFIGURED ? await import("https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm") : {};
const sb = CONFIGURED ? createClient(CFG.supabaseUrl, CFG.supabaseAnonKey, { auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true } }) : null;

export const CATEGORIES = { "spawn": "Spawns", "hubs": "Hubs & Lobbies", "survival-smp": "Survival / SMP", "skyblock": "SkyBlock", "prison": "Prison", "factions": "Factions", "arenas-pvp": "Arenas & PvP", "minigames": "BedWars & Minigames", "dungeons": "Dungeons & Boss Arenas", "rpg": "RPG", "exploration": "Exploration", "floating-islands": "Floating Islands", "assets": "Asset Packs", "bundles": "Bundles", "free": "Free Maps" };
export const THEMES = { "medieval": "Medieval", "fantasy": "Fantasy / Magic", "nature": "Nature", "sci-fi": "Sci-Fi / Space", "candy": "Candy / Sweet", "halloween": "Halloween", "christmas": "Snow / Christmas", "underwater": "Underwater", "oriental": "Oriental", "nether": "Nether", "end": "End", "greek-roman": "Greek / Roman", "wild-west": "Wild West", "modern": "Modern / City", "tropical": "Tropical / Island", "pirate": "Pirate", "multi": "Multi Theme" };
export const VERSIONS = { "1.8": "Java 1.8+", "1.12": "Java 1.12+", "1.16": "Java 1.16+", "1.19": "Java 1.19+", "1.20": "Java 1.20+", "1.21": "Java 1.21+", "bedrock": "Bedrock" };
const COLS = "id,slug,title,short_desc,description,price,compare_price,category,themes,versions,size,images,exclusive,status,featured,sales_count,seller_name,seller_id,created_at";

// ------------------------------------------------------------------ utils
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
export const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const usd = (n) => Number(n) === 0 ? "FREE" : "$" + Number(n).toFixed(2);
const qs = (k) => new URLSearchParams(location.search).get(k);
function toast(msg, type = "ok") {
  let t = $("#fwl-toast");
  if (!t) { t = document.createElement("div"); t.id = "fwl-toast"; t.setAttribute("role", "status"); document.body.appendChild(t); }
  t.className = "toast " + type; t.textContent = msg; t.hidden = false;
  clearTimeout(toast._t); toast._t = setTimeout(() => { t.hidden = true; }, 5000);
}
function setBusy(btn, busy, label) {
  if (!btn) return;
  if (busy) { btn.dataset.label = btn.textContent; btn.textContent = label || "Please wait…"; btn.disabled = true; }
  else { btn.textContent = btn.dataset.label || btn.textContent; btn.disabled = false; }
}
function notConfigured(el) {
  if (el) el.innerHTML = `<div class="notice">The shop is being set up. Check back soon or <a href="https://discord.gg/57sGRQnecb">ask us on Discord</a>.</div>`;
}
function friendly(err) {
  const m = (err && (err.message || err.error_description || err.error)) || String(err || "Something went wrong");
  if (/Invalid login credentials/i.test(m)) return "Wrong email or password.";
  if (/Email not confirmed/i.test(m)) return "Please confirm your email first. Check your inbox (and spam).";
  if (/User already registered/i.test(m)) return "An account with this email already exists. Log in instead.";
  if (/Password should be/i.test(m)) return "Password must be at least 8 characters.";
  if (/rate limit/i.test(m)) return "Too many attempts. Please wait a minute and try again.";
  return m;
}

// ------------------------------------------------------------------ auth + profile
let _profile = null;
export async function getSession() { if (!sb) return null; const { data } = await sb.auth.getSession(); return data.session; }
export async function getProfile(force = false) {
  if (!sb) return null;
  if (_profile && !force) return _profile;
  const s = await getSession(); if (!s) return (_profile = null);
  const { data } = await sb.from("profiles").select("id,email,display_name,role,paypal_email,bio").eq("id", s.user.id).maybeSingle();
  _profile = data ? { ...data, confirmed: !!s.user.email_confirmed_at } : null;
  return _profile;
}
async function api(action, payload = {}) {
  const s = await getSession();
  if (!s) throw new Error("Please log in first.");
  const r = await fetch(`${CFG.supabaseUrl}/functions/v1/shop`, {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: `Bearer ${s.access_token}`, apikey: CFG.supabaseAnonKey },
    body: JSON.stringify({ action, ...payload }),
  });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) { const e = new Error(j.error || "Request failed"); e.data = j; e.status = r.status; throw e; }
  return j;
}
function loginUrl(next) { return `/account?next=${encodeURIComponent(next || location.pathname + location.search)}`; }

// ------------------------------------------------------------------ cart
const CART_KEY = "fwl_cart_v1";
export const cart = {
  get() { try { const v = JSON.parse(localStorage.getItem(CART_KEY) || "[]"); return Array.isArray(v) ? v.filter((x) => typeof x === "string").slice(0, 25) : []; } catch { return []; } },
  set(ids) { try { localStorage.setItem(CART_KEY, JSON.stringify([...new Set(ids)].slice(0, 25))); } catch (e) { void e; } updateCartBadge(); },
  add(id) { const c = cart.get(); if (!c.includes(id)) c.push(id); cart.set(c); },
  remove(id) { cart.set(cart.get().filter((x) => x !== id)); },
  clear() { cart.set([]); },
};
function updateCartBadge() { const n = cart.get().length; $$(".cart-count").forEach((b) => { b.textContent = n; b.hidden = n === 0; }); }

async function navUser() {
  const slot = $("#nav-account"); if (!slot) return;
  const p = await getProfile();
  slot.innerHTML = p
    ? `<a href="/account" class="navacct" title="My account">${esc(p.display_name)}</a>`
    : `<a href="/account" class="navacct">Log in</a>`;
}

// ------------------------------------------------------------------ catalogue (Supabase when connected, otherwise /shop/builds.json)
const CAT_SINGLE = {"spawn": "Spawn", "hubs": "Hub", "survival-smp": "SMP Spawn", "skyblock": "SkyBlock Spawn", "prison": "Prison Build", "factions": "Factions Spawn", "arenas-pvp": "PvP Arena", "minigames": "Minigame Map", "dungeons": "Dungeon", "rpg": "RPG Build", "exploration": "Exploration Map", "floating-islands": "Floating Island", "assets": "Asset Pack", "bundles": "Bundle", "free": "Free Map"};
export const SIZES = { small: "Small", medium: "Medium", big: "Big", huge: "Huge", pack: "Pack" };
const QUICK = { new: "New arrivals", sale: "On sale", exclusive: "Exclusive", free: "Free" };
const NEW_DAYS = 30;
// Same rules as size_bucket() in _shop_build.py
export function sizeBucket(sz) {
  const s = String(sz || "").toLowerCase();
  const nums = (s.match(/\d+/g) || []).map(Number);
  if (/pack|maps|arenas|mines|assets|koths|islands/.test(s)) return "pack";
  if (nums.length >= 2) { const m = Math.max(nums[0], nums[1]); return m <= 200 ? "small" : m <= 450 ? "medium" : m <= 900 ? "big" : "huge"; }
  return "";
}
let _catalog = null;
async function getCatalog() {
  if (_catalog) return _catalog;
  _catalog = (async () => {
    if (sb) { try { return await fetchApproved(); } catch (e) { console.warn("Supabase catalogue failed, using static list", e); } }
    try { const r = await fetch("/shop/builds.json", { cache: "no-cache" }); if (r.ok) return (await r.json()).filter((b) => !b.status || b.status === "approved"); } catch (e) { void e; }
    return [];
  })();
  return _catalog;
}

// ------------------------------------------------------------------ bundle deal: every 3 paid builds, the cheapest one is free
export const DEAL = { every: 3, text: "Buy 3 builds, get the cheapest free" };
export function applyDeal(items) {
  const paid = items.filter((b) => Number(b.price) > 0);
  const nFree = Math.floor(paid.length / DEAL.every);
  const free = new Set([...paid].sort((a, b) => Number(a.price) - Number(b.price)).slice(0, nFree).map((b) => b.id));
  const cents = (n) => Math.round(Number(n) * 100);
  const subtotal = paid.reduce((s, b) => s + cents(b.price), 0);
  const discount = paid.filter((b) => free.has(b.id)).reduce((s, b) => s + cents(b.price), 0);
  const saleSavings = paid.reduce((s, b) => s + Math.max(0, cents(b.compare_price || 0) - cents(b.price)), 0);
  const toNext = paid.length === 0 ? DEAL.every : (DEAL.every - (paid.length % DEAL.every)) % DEAL.every;
  return { free, nFree, subtotal: subtotal / 100, discount: discount / 100, total: (subtotal - discount) / 100, savings: (discount + saleSavings) / 100, toNext, count: paid.length };
}

// ------------------------------------------------------------------ cards (keep identical to card() in _shop_build.py)
export function card(b) {
  const img = (b.images && b.images[0]) || "/assets/img/e5af236e6c5c.jpg";
  const price = Number(b.price), cp = Number(b.compare_price || 0);
  const sale = cp > price;
  const sold = b.status === "sold";
  const single = CAT_SINGLE[b.category] || "Build";
  const sz = sizeBucket(b.size);
  const tags = `<span class="ptag">${esc(single)}</span>${sz ? `<span class="ptag">${SIZES[sz]}</span>` : ""}`;
  const flags = `${sale ? `<span class="poff">-${Math.round((1 - price / cp) * 100)}%</span>` : ""}${b.exclusive ? '<span class="pexcl">Exclusive</span>' : ""}${price === 0 ? '<span class="pfree">Free</span>' : ""}${sold ? '<span class="psold">Sold</span>' : ""}`;
  return `<article class="pcard${sold ? " is-sold" : ""}" data-id="${esc(b.id)}"><a href="/shop/${esc(b.slug)}" class="pimg"><img src="${esc(img)}" alt="${esc(b.title)} – premade Minecraft ${esc(single.toLowerCase())} by ${esc(b.seller_name || "FWL Studios")}" loading="lazy" width="640" height="400"><span class="ptags">${tags}</span><span class="pflags">${flags}</span></a>
<div class="pmeta"><h3><a href="/shop/${esc(b.slug)}">${esc(b.title)}</a></h3><p class="pdesc">${esc(b.short_desc || "")}</p>
<div class="prow"><span class="price">${sale ? `<s>${usd(cp)}</s> ` : ""}${usd(price)}</span>${sold ? "" : `<button class="btn mini add-cart" data-id="${esc(b.id)}" data-price="${esc(b.price)}">${price === 0 ? "Get free" : "Add to cart"}</button>`}</div></div></article>`;
}
function bindAddButtons(root = document) {
  $$(".add-cart", root).forEach((btn) => {
    if (btn.dataset.bound) return; btn.dataset.bound = "1";
    if (Number(btn.dataset.price) > 0 && cart.get().includes(btn.dataset.id)) { btn.textContent = "In cart ✓"; btn.classList.add("incart"); }
    btn.addEventListener("click", async (e) => {
      e.preventDefault();
      const id = btn.dataset.id;
      if (Number(btn.dataset.price) === 0) return claimFree(id, btn);
      cart.add(id); syncAddButtons(); openDrawer();
    });
  });
}
function syncAddButtons() {
  const ids = cart.get();
  $$(".add-cart").forEach((btn) => {
    if (Number(btn.dataset.price) === 0) return;
    const on = ids.includes(btn.dataset.id);
    btn.textContent = on ? "In cart ✓" : "Add to cart"; btn.classList.toggle("incart", on);
  });
}
async function claimFree(id, btn) {
  if (!sb) { toast("Free downloads open when accounts go live. Check back soon!", "err"); return; }
  const p = await getProfile();
  if (!p) { location.href = loginUrl(); return; }
  if (!p.confirmed) { toast("Please confirm your email first.", "err"); return; }
  setBusy(btn, true, "Adding…");
  try { await api("claim_free", { build_id: id }); toast("Added to your library!"); location.href = "/purchases"; }
  catch (e) { toast(friendly(e), "err"); setBusy(btn, false); }
}

async function fetchApproved() {
  const { data, error } = await sb.from("builds").select(COLS).eq("status", "approved").order("created_at", { ascending: false }).limit(500);
  if (error) throw error;
  return data || [];
}

// ------------------------------------------------------------------ SHOP (catalogue with filters)
const PROMO = `<div class="promo" role="note"><small>Limited deal</small><h3>Your 3rd build <span>free</span></h3><p>Add any 3 builds to your cart and the cheapest one is free. No code needed.</p><button type="button" class="btn gold" data-open-cart>Open my cart</button></div>`;
async function pageShop() {
  const grid = $("#shop-grid"); if (!grid) return;
  bindAddButtons();
  const all = await getCatalog();
  const csv = (k) => (qs(k) || "").split(",").map((x) => x.trim()).filter(Boolean);
  const state = {
    category: new Set(grid.dataset.cat ? [grid.dataset.cat] : csv("category")),
    theme: new Set(grid.dataset.theme ? [grid.dataset.theme] : csv("theme")),
    version: new Set(grid.dataset.ver ? [grid.dataset.ver] : csv("version")),
    size: new Set(csv("size")), quick: new Set(csv("quick")), q: qs("q") || "", sort: qs("sort") || "featured",
  };
  const search = $("#shop-search"), sort = $("#shop-sort"), count = $("#shop-count"), chipsEl = $("#active-chips");
  if (search) search.value = state.q; if (sort) sort.value = state.sort;
  const now = Date.now();
  const isNew = (b) => b.created_at && now - new Date(b.created_at).getTime() < NEW_DAYS * 864e5;
  const label = { category: (v) => CATEGORIES[v], theme: (v) => THEMES[v], version: (v) => VERSIONS[v], size: (v) => SIZES[v], quick: (v) => QUICK[v] };
  function matches(b, skip) {
    const q = state.q.toLowerCase();
    const hay = [b.title, b.short_desc, CATEGORIES[b.category], CAT_SINGLE[b.category], ...(b.themes || []).map((t) => THEMES[t]), SIZES[sizeBucket(b.size)], b.size].join(" ").toLowerCase();
    return (skip === "category" || !state.category.size || state.category.has(b.category)) &&
      (skip === "theme" || !state.theme.size || (b.themes || []).some((t) => state.theme.has(t))) &&
      (skip === "version" || !state.version.size || (b.versions || []).some((v) => state.version.has(v))) &&
      (skip === "size" || !state.size.size || state.size.has(sizeBucket(b.size))) &&
      (!state.quick.has("new") || isNew(b)) && (!state.quick.has("sale") || Number(b.compare_price) > Number(b.price)) &&
      (!state.quick.has("exclusive") || b.exclusive) && (!state.quick.has("free") || Number(b.price) === 0) &&
      (!q || q.split(/\s+/).every((w) => hay.includes(w)));
  }
  function syncUrl() {
    if (grid.dataset.static === "1") return; // category/theme/version pages keep their clean URL
    const p = new URLSearchParams();
    ["category", "theme", "version", "size", "quick"].forEach((k) => state[k].size && p.set(k, [...state[k]].join(",")));
    if (state.q) p.set("q", state.q); if (state.sort !== "featured") p.set("sort", state.sort);
    history.replaceState(null, "", location.pathname + (p.toString() ? "?" + p : "") + location.hash);
  }
  function render() {
    let list = all.filter((b) => matches(b));
    if (state.sort === "price-asc") list.sort((a, b) => a.price - b.price);
    else if (state.sort === "price-desc") list.sort((a, b) => b.price - a.price);
    else if (state.sort === "popular") list.sort((a, b) => (b.sales_count || 0) - (a.sales_count || 0));
    else if (state.sort === "new") list.sort((a, b) => new Date(b.created_at) - new Date(a.created_at));
    else list.sort((a, b) => (b.featured ? 1 : 0) - (a.featured ? 1 : 0) || new Date(b.created_at) - new Date(a.created_at));
    const cards = list.map(card);
    if (cards.length >= 4) cards.splice(Math.min(8, cards.length), 0, PROMO);
    grid.innerHTML = list.length ? cards.join("") : all.length
      ? `<div class="notice empty-shop">No builds match these filters. <button type="button" class="link" data-clear>Clear filters</button> or <a href="/minecraft-builder-for-hire">order a custom build</a>.</div>`
      : `<div class="notice empty-shop">New builds are being added. <a href="/minecraft-builder-for-hire">Order a custom build</a> or check back soon.</div>`;
    if (count) count.textContent = `${list.length} build${list.length === 1 ? "" : "s"}`;
    // option state + live counts (each group counted with the other filters applied)
    $$("[data-f][data-v]").forEach((el) => {
      const f = el.dataset.f; if (!state[f]) return;
      el.classList.toggle("on", state[f].has(el.dataset.v));
      const c = $(".fc", el);
      if (c && f !== "quick") c.textContent = all.filter((b) => matches(b, f) && (f === "category" ? b.category === el.dataset.v : f === "size" ? sizeBucket(b.size) === el.dataset.v : (b[f === "theme" ? "themes" : "versions"] || []).includes(el.dataset.v))).length;
    });
    const act = [];
    ["quick", "category", "theme", "version", "size"].forEach((k) => state[k].forEach((v) => act.push(`<button type="button" class="achip" data-f="${k}" data-v="${esc(v)}">${esc(label[k](v) || v)} <span aria-hidden="true">×</span></button>`)));
    if (state.q) act.push(`<button type="button" class="achip" data-f="q">“${esc(state.q)}” <span aria-hidden="true">×</span></button>`);
    if (chipsEl) chipsEl.innerHTML = act.join("") + (act.length > 1 ? '<button type="button" class="link" data-clear>Clear all</button>' : "");
    bindAddButtons(grid);
    syncUrl();
  }
  function clearAll() { ["category", "theme", "version", "size", "quick"].forEach((k) => state[k].clear()); state.q = ""; if (search) search.value = ""; render(); }
  document.addEventListener("click", (e) => {
    const t = e.target.closest("[data-f][data-v], .achip, [data-clear], .ptag-btn, #f-clear, #f-toggle, .fmore");
    if (!t) return;
    if (t.matches("[data-clear], #f-clear")) { e.preventDefault(); return clearAll(); }
    if (t.id === "f-toggle") { $("#shop-filters")?.classList.toggle("open"); return; }
    if (t.classList.contains("fmore")) { const l = t.previousElementSibling; l.classList.toggle("short"); t.textContent = l.classList.contains("short") ? "Show all" : "Show less"; return; }
    if (t.classList.contains("ptag-btn")) { state.q = t.dataset.q; if (search) search.value = state.q; render(); grid.scrollIntoView({ behavior: "smooth", block: "start" }); return; }
    if (t.classList.contains("achip") && t.dataset.f === "q") { state.q = ""; if (search) search.value = ""; return render(); }
    const f = t.dataset.f; if (!state[f] || !(state[f] instanceof Set)) return;
    e.preventDefault();
    const v = t.dataset.v;
    if (t.classList.contains("ctile")) { state.category.clear(); state.category.add(v); render(); grid.scrollIntoView({ behavior: "smooth", block: "start" }); return; }
    state[f].has(v) ? state[f].delete(v) : state[f].add(v);
    render();
  });
  // search inside a long filter list (themes)
  $$(".fsearch").forEach((inp) => inp.addEventListener("input", () => {
    const q = inp.value.toLowerCase(), list = inp.nextElementSibling;
    list.classList.toggle("short", !q);
    $$(".fopt", list).forEach((o) => { o.hidden = !!q && !o.textContent.toLowerCase().includes(q); });
  }));
  let tmr; search && search.addEventListener("input", () => { clearTimeout(tmr); tmr = setTimeout(() => { state.q = search.value.trim(); render(); }, 120); });
  search && search.addEventListener("keydown", (e) => { if (e.key === "Enter") grid.scrollIntoView({ behavior: "smooth", block: "start" }); });
  sort && sort.addEventListener("change", () => { state.sort = sort.value; render(); });
  render();
}

// ------------------------------------------------------------------ CART DRAWER (slides in on every shop page)
function drawerEl() {
  let d = $("#cart-drawer");
  if (d) return d;
  d = document.createElement("div");
  d.id = "cart-drawer"; d.className = "drawer"; d.hidden = true;
  d.innerHTML = `<div class="dshade" data-close></div><aside class="dpanel" role="dialog" aria-modal="true" aria-labelledby="dtitle"><div class="dhead"><h2 id="dtitle">Your cart</h2><button type="button" class="dx" data-close aria-label="Close cart">×</button></div><div class="dbody"></div></aside>`;
  document.body.appendChild(d);
  d.addEventListener("click", (e) => {
    if (e.target.closest("[data-close]")) return closeDrawer();
    const rm = e.target.closest(".drm"); if (rm) { cart.remove(rm.dataset.id); syncAddButtons(); return renderDrawer(); }
    const up = e.target.closest(".dup-add"); if (up) { cart.add(up.dataset.id); syncAddButtons(); return renderDrawer(); }
    const pol = e.target.closest("[data-policy]"); if (pol) { e.preventDefault(); openPolicies(pol.dataset.policy); }
  });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !d.hidden) closeDrawer(); });
  return d;
}
export async function openDrawer() {
  const d = drawerEl(); d.hidden = false; document.documentElement.classList.add("noscroll");
  requestAnimationFrame(() => d.classList.add("show"));
  await renderDrawer(); $(".dx", d)?.focus();
}
function closeDrawer() {
  const d = $("#cart-drawer"); if (!d) return;
  d.classList.remove("show"); document.documentElement.classList.remove("noscroll");
  setTimeout(() => { d.hidden = true; }, 220);
}
function dealBar(dl) {
  const pct = dl.count === 0 ? 0 : dl.toNext === 0 ? 100 : ((DEAL.every - dl.toNext) / DEAL.every) * 100;
  const msg = dl.toNext === 0 && dl.count
    ? `<b>${dl.nFree} free build${dl.nFree > 1 ? "s" : ""} unlocked!</b> Add ${DEAL.every} more for another one.`
    : `Add <b>${dl.toNext} more build${dl.toNext > 1 ? "s" : ""}</b> and the cheapest is free`;
  return `<div class="dealbar"><p>${msg}</p><div class="dbar"><div style="width:${pct}%"></div></div></div>`;
}
async function renderDrawer() {
  const d = drawerEl(), body = $(".dbody", d);
  const all = await getCatalog();
  const ids = cart.get();
  const items = ids.map((id) => all.find((b) => b.id === id)).filter((b) => b && Number(b.price) > 0 && b.status !== "sold");
  if (items.length !== ids.length && all.length) cart.set(items.map((b) => b.id));
  const dl = applyDeal(items);
  $("#dtitle", d).innerHTML = `Your cart <span class="dcount">${items.length}</span>`;
  if (!items.length) {
    body.innerHTML = `${dealBar(dl)}<div class="dempty"><p>Your cart is empty.</p><a class="btn gold" href="/shop/">Browse builds</a></div>${upsell(all, ids, items)}`;
    return;
  }
  body.innerHTML = `${dealBar(dl)}<ul class="ditems">${items.map((b) => `<li><img src="${esc((b.images || [])[0] || "/assets/img/e5af236e6c5c.jpg")}" alt=""><div><a href="/shop/${esc(b.slug)}">${esc(b.title)}</a><small>${esc(CAT_SINGLE[b.category] || "")}${b.exclusive ? " · Exclusive" : ""}</small>
    <span class="dprice">${dl.free.has(b.id) ? `<s>${usd(b.price)}</s> <b class="freetag">FREE · 3 for 2</b>` : `${Number(b.compare_price) > Number(b.price) ? `<s>${usd(b.compare_price)}</s> ` : ""}${usd(b.price)}`}</span></div>
    <button type="button" class="drm" data-id="${esc(b.id)}" aria-label="Remove ${esc(b.title)}">×</button></li>`).join("")}</ul>
    ${upsell(all, ids, items)}
    <div class="dsum"><div><span>Subtotal</span><span>${usd(dl.subtotal)}</span></div>${dl.discount ? `<div class="disc"><span>3 for 2 discount</span><span>−${usd(dl.discount)}</span></div>` : ""}
    <div class="dtotal"><span>Total</span><b>${usd(dl.total)}</b></div>${dl.savings ? `<p class="saved">You save ${usd(dl.savings)}</p>` : ""}
    <a class="btn gold block" href="/cart">Checkout</a><p class="dtrust"><span>⚡ Instant download</span><span>🔒 Secure checkout</span></p>
    <p class="dpol">By checking out you agree to our <a href="/terms" data-policy="terms">Terms</a>, <a href="/terms#refunds" data-policy="refunds">Refund policy</a> and <a href="/terms#s14" data-policy="privacy">Privacy policy</a>.</p></div>`;
}
function upsell(all, ids, items) {
  const cats = new Set(items.map((b) => b.category));
  const pool = all.filter((b) => !ids.includes(b.id) && Number(b.price) > 0 && b.status !== "sold");
  const pick = [...pool.filter((b) => cats.has(b.category)), ...pool.filter((b) => !cats.has(b.category))].slice(0, 3);
  if (!pick.length) return "";
  const dl = applyDeal(items);
  const head = items.length && dl.toNext ? `Add ${dl.toNext} more · cheapest one free` : "You might also like";
  return `<div class="dup"><h3>${head}</h3>${pick.map((b) => `<div class="dupi"><img src="${esc((b.images || [])[0] || "/assets/img/e5af236e6c5c.jpg")}" alt=""><div><a href="/shop/${esc(b.slug)}">${esc(b.title)}</a><span>${usd(b.price)}</span></div><button type="button" class="dup-add" data-id="${esc(b.id)}" aria-label="Add ${esc(b.title)} to cart">+</button></div>`).join("")}</div>`;
}

// ------------------------------------------------------------------ POLICIES (modal with Terms, Refund, Privacy, Contact from /terms)
const POLICIES = { refunds: ["Refund policy", "#refunds"], privacy: ["Privacy policy", "#s14"], terms: ["Terms of Service", "all"], contact: ["Contact", "#s19"] };
let _terms = null;
async function openPolicies(which = "terms") {
  let dlg = $("#policy-dlg");
  if (!dlg) {
    dlg = document.createElement("dialog"); dlg.id = "policy-dlg"; dlg.className = "dlg policy";
    dlg.innerHTML = `<div class="polhead"><h2>Terms and policies</h2><button type="button" class="dx" aria-label="Close">×</button></div><label class="fine">Policy <select id="pol-sel">${Object.entries(POLICIES).map(([k, v]) => `<option value="${k}">${v[0]}</option>`).join("")}</select></label><div class="polbody"></div>`;
    document.body.appendChild(dlg);
    $(".dx", dlg).onclick = () => dlg.close();
    dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });
    $("#pol-sel", dlg).onchange = (e) => showPolicy(e.target.value);
  }
  $("#pol-sel", dlg).value = which; dlg.showModal(); await showPolicy(which);
}
async function showPolicy(which) {
  const body = $("#policy-dlg .polbody");
  body.innerHTML = '<p class="fine">Loading…</p>';
  try {
    if (!_terms) { const r = await fetch("/terms"); _terms = new DOMParser().parseFromString(await r.text(), "text/html"); }
    const sel = POLICIES[which][1];
    const nodes = sel === "all" ? $$("section[id^='s'], section#refunds", _terms) : [$(sel, _terms)].filter(Boolean);
    body.innerHTML = nodes.map((n) => n.outerHTML).join("") || '<p>See our <a href="/terms">Terms of Service</a>.</p>';
    body.scrollTop = 0;
  } catch { body.innerHTML = '<p>Could not load. Read our <a href="/terms">Terms of Service</a>.</p>'; }
}

// ------------------------------------------------------------------ PRODUCT
async function pageProduct() {
  const root = $("#product"); if (!root) return;
  // gallery
  $$(".thumbs img", root).forEach((t) => t.addEventListener("click", () => { $(".gmain img", root).src = t.dataset.full; $(".gmain img", root).alt = t.alt; }));
  const id = root.dataset.id;
  const btn = $("#buy-btn");
  if (!sb) {
    const price = Number($(".bigprice", root)?.dataset.price ?? (btn && /free/i.test(btn.textContent) ? 0 : 1));
    btn && btn.addEventListener("click", () => { if (price === 0) return claimFree(id, btn); cart.add(id); location.href = "/cart"; });
    const add = $("#add-btn");
    add && add.addEventListener("click", () => { cart.add(id); add.textContent = "In cart ✓"; openDrawer(); });
    return;
  }
  // live status (sold / price changes)
  const { data: b } = await sb.from("builds").select(COLS).eq("id", id).maybeSingle();
  if (!b || b.status !== "approved") {
    if (btn) { btn.outerHTML = `<div class="notice">${b && b.status === "sold" ? "This exclusive build has been sold." : "This build is not available right now."} <a href="/shop/">Browse the shop</a></div>`; }
    return;
  }
  const s = await getSession();
  if (s && btn) {
    const { data: own } = await sb.from("orders").select("id").eq("build_id", id).eq("buyer_id", s.user.id).in("status", ["paid", "free"]).limit(1);
    if (own && own.length) { btn.outerHTML = `<a class="btn gold" href="/purchases">You own this · Download</a>`; return; }
  }
  if (!btn) return;
  btn.addEventListener("click", async () => {
    if (Number(b.price) === 0) return claimFree(id, btn);
    cart.add(id); location.href = "/cart";
  });
  const add = $("#add-btn");
  add && add.addEventListener("click", () => { cart.add(id); add.textContent = "In cart ✓"; openDrawer(); });
}

// Fallback renderer for builds that don't have a pre-rendered page yet (/build?b=slug)
async function pageBuildFallback() {
  const el = $("#build-live"); if (!el) return;
  if (!sb) return notConfigured(el);
  const slug = qs("b") || "";
  const { data: b } = await sb.from("builds").select(COLS).eq("slug", slug).maybeSingle();
  if (!b) { el.innerHTML = `<div class="notice">Build not found. <a href="/shop/">Browse the shop</a></div>`; return; }
  document.title = `${b.title} | FWL Studios Shop`;
  const imgs = (b.images || []);
  el.innerHTML = `<div id="product" data-id="${esc(b.id)}" class="product">
    <div class="pgallery"><div class="gmain"><img src="${esc(imgs[0] || "/assets/img/e5af236e6c5c.jpg")}" alt="${esc(b.title)}"></div>
    <div class="thumbs">${imgs.map((u, i) => `<img src="${esc(u)}" data-full="${esc(u)}" alt="${esc(b.title)} screenshot ${i + 1}" loading="lazy">`).join("")}</div></div>
    <div class="pinfo"><h1>${esc(b.title)}</h1><p class="by">by ${esc(b.seller_name)}</p>
    <p class="bigprice">${b.compare_price ? `<s>${usd(b.compare_price)}</s> ` : ""}${usd(b.price)}</p>
    <p>${esc(b.short_desc)}</p>
    <div class="ctas"><button id="buy-btn" class="btn gold">${Number(b.price) === 0 ? "Get it free" : "Buy now"}</button>${Number(b.price) > 0 ? '<button id="add-btn" class="btn line">Add to cart</button>' : ""}</div>
    <div class="desc">${esc(b.description).replace(/\n/g, "<br>")}</div></div></div>`;
  await pageProduct();
}

// ------------------------------------------------------------------ CART + PAYPAL
let paypalLoaded = null;
function loadPayPal() {
  if (paypalLoaded) return paypalLoaded;
  paypalLoaded = new Promise((res, rej) => {
    const s = document.createElement("script");
    s.src = `https://www.paypal.com/sdk/js?client-id=${encodeURIComponent(CFG.paypalClientId)}&currency=USD&intent=capture&components=buttons`;
    s.onload = res; s.onerror = () => rej(new Error("PayPal could not load. Disable ad blockers and reload."));
    document.head.appendChild(s);
  });
  return paypalLoaded;
}
async function pageCart() {
  const el = $("#cart"); if (!el) return;
  const all = await getCatalog();
  const ids = cart.get();
  if (!ids.length) { el.innerHTML = `<div class="empty"><h2>Your cart is empty</h2><p>Find a spawn, hub or map for your server. ${esc(DEAL.text)}.</p><a class="btn gold" href="/shop/">Browse the shop</a></div>`; return; }
  const avail = ids.map((id) => all.find((b) => b.id === id)).filter((b) => b && Number(b.price) > 0 && b.status !== "sold");
  const gone = ids.length - avail.length;
  if (gone && all.length) cart.set(avail.map((b) => b.id));
  const dl = applyDeal(avail);
  el.innerHTML = `<div class="cartgrid"><div>
    ${dealBar(dl)}
    ${gone && all.length ? `<div class="notice">${gone} item(s) were removed because they were sold or are no longer available.</div>` : ""}
    ${avail.map((b) => `<div class="citem"><img src="${esc((b.images || [])[0] || "/assets/img/e5af236e6c5c.jpg")}" alt=""><div><a href="/shop/${esc(b.slug)}"><b>${esc(b.title)}</b></a><small>${esc(CATEGORIES[b.category] || "")}${b.exclusive ? " · Exclusive, 1 copy" : ""}</small></div><span class="price">${dl.free.has(b.id) ? `<s>${usd(b.price)}</s> <b class="freetag">FREE</b>` : usd(b.price)}</span><button class="link rm" data-id="${esc(b.id)}" aria-label="Remove ${esc(b.title)}">Remove</button></div>`).join("")}
    </div><aside class="checkout"><h2>Order summary</h2>
    <div class="sumrow sm"><span>Subtotal (${avail.length} build${avail.length === 1 ? "" : "s"})</span><span>${usd(dl.subtotal)}</span></div>
    ${dl.discount ? `<div class="sumrow sm disc"><span>3 for 2 discount</span><span>−${usd(dl.discount)}</span></div>` : ""}
    <div class="sumrow"><span>Total</span><b>${usd(dl.total)}</b></div>${dl.savings ? `<p class="saved">Total savings ${usd(dl.savings)}</p>` : ""}
    <div id="pay-area"></div>
    <p class="fine">Instant download after payment. Files are delivered in your <a href="/purchases">purchases</a> and by email.</p>
    <p class="fine">By paying you agree to our <a href="/terms" data-policy="terms">Terms</a>, <a href="/terms#refunds" data-policy="refunds">Refund policy</a> and <a href="/terms#s14" data-policy="privacy">Privacy policy</a>.</p></aside></div>`;
  $$(".rm", el).forEach((b) => b.addEventListener("click", () => { cart.remove(b.dataset.id); pageCart(); }));
  $$("[data-policy]", el).forEach((a) => a.addEventListener("click", (e) => { e.preventDefault(); openPolicies(a.dataset.policy); }));
  if (!avail.length) return;
  const pay = $("#pay-area");
  if (!sb || !CFG.paypalClientId) { pay.innerHTML = `<button class="btn gold block" disabled>Checkout opens soon</button><p class="fine">Payments are being connected. Your cart is saved on this device.</p>`; return; }
  const p = await getProfile();
  if (!p) { pay.innerHTML = `<a class="btn gold block" href="${loginUrl("/cart")}">Log in to check out</a><p class="fine">New here? Creating an account takes 30 seconds.</p>`; return; }
  if (!p.confirmed) { pay.innerHTML = `<div class="notice">Confirm your email to check out. <button class="link" id="resend">Resend email</button></div>`; $("#resend").onclick = () => resendConfirm(p.email); return; }
  pay.innerHTML = `<div id="paypal-buttons"></div><div id="pay-msg" class="fine"></div>`;
  try { await loadPayPal(); } catch (e) { pay.innerHTML = `<div class="notice">${esc(e.message)}</div>`; return; }
  window.paypal.Buttons({
    style: { layout: "vertical", color: "gold", shape: "rect", label: "pay" },
    // NOTE: the "shop" edge function must apply the same 3-for-2 rule (applyDeal) when it prices the order.
    createOrder: async () => {
      try { const o = await api("create_order", { items: avail.map((b) => b.id), deal: "3for2" }); return o.id; }
      catch (e) { toast(friendly(e), "err"); if (e.status === 409) setTimeout(() => pageCart(), 1500); throw e; }
    },
    onApprove: async (d) => {
      $("#pay-msg").textContent = "Confirming your payment…";
      try { await api("capture_order", { order_id: d.orderID }); cart.clear(); location.href = "/purchases?thanks=1"; }
      catch (e) { $("#pay-msg").textContent = friendly(e); toast(friendly(e), "err"); }
    },
    onError: () => toast("PayPal had a problem. You were not charged. Please try again.", "err"),
  }).render("#paypal-buttons");
}

async function resendConfirm(email) {
  try { const { error } = await sb.auth.resend({ type: "signup", email, options: { emailRedirectTo: SITE + "/account?confirmed=1" } }); if (error) throw error; toast("Confirmation email sent. Check your inbox."); }
  catch (e) { toast(friendly(e), "err"); }
}
async function pageAccount() {
  const el = $("#account"); if (!el) return;
  if (!sb) return notConfigured(el);
  const next = qs("next");
  const safeNext = next && next.startsWith("/") && !next.startsWith("//") ? next : null;
  sb.auth.onAuthStateChange((ev) => { if (ev === "PASSWORD_RECOVERY") showReset(); });
  if (location.hash.includes("type=recovery") || qs("reset") === "1") { const s = await getSession(); if (s) return showReset(); }
  const p = await getProfile(true);
  if (p) {
    if (qs("confirmed") === "1") toast("Email confirmed. Welcome to FWL Studios!");
    if (safeNext && p.confirmed) { location.href = safeNext; return; }
    el.innerHTML = `<div class="panel"><h2>Hi, ${esc(p.display_name)}</h2>
      <p>${esc(p.email)} · <span class="badge">${p.role === "seller" ? "Freelancer" : p.role === "admin" ? "Owner" : "Buyer"}</span></p>
      ${p.confirmed ? "" : `<div class="notice">Please confirm your email. <button class="link" id="resend">Resend email</button></div>`}
      <div class="cards">
        <a class="card" href="/purchases"><h3>My purchases</h3><p>Download the builds you bought.</p></a>
        <a class="card" href="/sell"><h3>${p.role === "buyer" ? "Sell your builds" : "Seller dashboard"}</h3><p>${p.role === "buyer" ? "Become an FWL freelancer and earn from your builds." : "Submit builds, see sales and earnings."}</p></a>
        ${p.role === "admin" ? `<a class="card" href="/admin"><h3>Admin panel</h3><p>Approve builds, orders and payouts.</p></a>` : ""}
        <a class="card" href="/shop/"><h3>Shop</h3><p>Browse premade and exclusive builds.</p></a>
      </div><button class="btn line" id="logout">Log out</button></div>`;
    $("#resend") && ($("#resend").onclick = () => resendConfirm(p.email));
    $("#logout").onclick = async () => { await sb.auth.signOut(); location.href = "/account"; };
    return;
  }
  const mode = qs("mode") === "register" ? "register" : "login";
  el.innerHTML = `<div class="panel auth">
    <div class="tabs"><button data-t="login">Log in</button><button data-t="register">Create account</button></div>
    <form id="f-login" class="form" novalidate>
      <label>Email<input type="email" name="email" autocomplete="email" required></label>
      <label>Password<input type="password" name="password" autocomplete="current-password" required minlength="8"></label>
      <button class="btn gold block" type="submit">Log in</button>
      <button class="link" type="button" id="forgot">Forgot password?</button>
    </form>
    <form id="f-register" class="form" novalidate hidden>
      <fieldset class="roles"><legend>I want to</legend>
        <label class="role"><input type="radio" name="role" value="buyer" checked><span><b>Buy builds</b><small>Download premade and exclusive builds</small></span></label>
        <label class="role"><input type="radio" name="role" value="seller"><span><b>Sell my builds</b><small>Join as a freelancer builder</small></span></label>
      </fieldset>
      <label>Display name<input name="display_name" autocomplete="nickname" required minlength="2" maxlength="40"></label>
      <label>Email<input type="email" name="email" autocomplete="email" required></label>
      <label>Password<input type="password" name="password" autocomplete="new-password" required minlength="8"><small>At least 8 characters.</small></label>
      <label class="check"><input type="checkbox" name="terms" required> I agree to the <a href="/terms" target="_blank">Terms of Service</a></label>
      <button class="btn gold block" type="submit">Create account</button>
    </form>
    <form id="f-forgot" class="form" novalidate hidden>
      <p>Enter your email and we'll send you a link to set a new password.</p>
      <label>Email<input type="email" name="email" autocomplete="email" required></label>
      <button class="btn gold block" type="submit">Send reset link</button>
      <button class="link" type="button" data-t="login">Back to log in</button>
    </form>
    <div id="auth-msg" class="authmsg" role="alert"></div></div>`;
  const show = (t) => { ["login", "register", "forgot"].forEach((x) => { $("#f-" + x).hidden = x !== t; }); $$(".tabs button").forEach((b) => b.classList.toggle("on", b.dataset.t === t)); $("#auth-msg").textContent = ""; };
  $$("[data-t]", el).forEach((b) => b.addEventListener("click", () => show(b.dataset.t)));
  $("#forgot").onclick = () => show("forgot");
  show(mode);
  const msg = (t, bad) => { const m = $("#auth-msg"); m.className = "authmsg " + (bad ? "bad" : "good"); m.innerHTML = t; };
  const valid = (f) => { if (!f.checkValidity()) { const bad = $$("input", f).find((i) => !i.checkValidity()); msg(esc(bad ? (bad.validationMessage || "Please check this field.") : "Please fill in all fields."), true); bad && bad.focus(); return false; } return true; };

  $("#f-login").addEventListener("submit", async (e) => {
    e.preventDefault(); const f = e.target; if (!valid(f)) return;
    const b = $("button[type=submit]", f); setBusy(b, true, "Logging in…");
    const { error } = await sb.auth.signInWithPassword({ email: f.email.value.trim(), password: f.password.value });
    setBusy(b, false);
    if (error) {
      msg(esc(friendly(error)) + (/not confirmed/i.test(error.message) ? ` <button class="link" id="rs">Resend confirmation email</button>` : ""), true);
      $("#rs") && ($("#rs").onclick = () => resendConfirm(f.email.value.trim()));
      return;
    }
    location.href = safeNext || "/account";
  });
  $("#f-register").addEventListener("submit", async (e) => {
    e.preventDefault(); const f = e.target; if (!valid(f)) return;
    const b = $("button[type=submit]", f); setBusy(b, true, "Creating account…");
    const role = f.role.value === "seller" ? "seller" : "buyer";
    const { data, error } = await sb.auth.signUp({
      email: f.email.value.trim(), password: f.password.value,
      options: { emailRedirectTo: SITE + "/account?confirmed=1" + (safeNext ? "&next=" + encodeURIComponent(safeNext) : ""), data: { role, display_name: f.display_name.value.trim() } },
    });
    setBusy(b, false);
    if (error) return msg(esc(friendly(error)), true);
    if (data.user && Array.isArray(data.user.identities) && data.user.identities.length === 0) return msg("An account with this email already exists. Log in instead.", true);
    f.reset(); f.hidden = true; $(".tabs").hidden = true;
    msg(`<b>Check your email!</b><br>We sent a confirmation link to <b>${esc(data.user ? data.user.email : "")}</b>. Click it to activate your account. It can take a minute; check spam too.`, false);
  });
  $("#f-forgot").addEventListener("submit", async (e) => {
    e.preventDefault(); const f = e.target; if (!valid(f)) return;
    const b = $("button[type=submit]", f); setBusy(b, true, "Sending…");
    const { error } = await sb.auth.resetPasswordForEmail(f.email.value.trim(), { redirectTo: SITE + "/account?reset=1" });
    setBusy(b, false);
    msg(error ? esc(friendly(error)) : "If an account exists for this email, a reset link is on its way.", !!error);
  });
  function showReset() {
    el.innerHTML = `<div class="panel auth"><h2>Set a new password</h2><form id="f-new" class="form" novalidate>
      <label>New password<input type="password" name="password" autocomplete="new-password" required minlength="8"></label>
      <button class="btn gold block" type="submit">Save password</button></form><div id="auth-msg" class="authmsg" role="alert"></div></div>`;
    $("#f-new").addEventListener("submit", async (e) => {
      e.preventDefault(); const f = e.target;
      if (f.password.value.length < 8) { $("#auth-msg").textContent = "Password must be at least 8 characters."; return; }
      const { error } = await sb.auth.updateUser({ password: f.password.value });
      if (error) { $("#auth-msg").textContent = friendly(error); return; }
      toast("Password updated."); setTimeout(() => { location.href = "/account"; }, 800);
    });
  }
}

// ------------------------------------------------------------------ PURCHASES
async function pagePurchases() {
  const el = $("#purchases"); if (!el) return;
  if (!sb) return notConfigured(el);
  const p = await getProfile();
  if (!p) { location.href = loginUrl(); return; }
  if (qs("thanks")) toast("Payment complete. Your builds are ready to download!");
  const { data: orders } = await sb.from("orders").select("id,build_id,build_title,price,status,created_at").eq("buyer_id", p.id).in("status", ["paid", "free"]).order("created_at", { ascending: false });
  if (!orders || !orders.length) { el.innerHTML = `<div class="empty"><h2>No purchases yet</h2><a class="btn gold" href="/shop/">Browse the shop</a></div>`; return; }
  const ids = orders.map((o) => o.build_id);
  const { data: builds } = await sb.from("builds").select("id,slug,images,status").in("id", ids);
  const bm = Object.fromEntries((builds || []).map((b) => [b.id, b]));
  el.innerHTML = `<div class="olist">${orders.map((o) => { const b = bm[o.build_id] || {}; return `<div class="citem"><img src="${esc((b.images || [])[0] || "/assets/img/e5af236e6c5c.jpg")}" alt=""><div><b>${esc(o.build_title)}</b><small>${new Date(o.created_at).toLocaleDateString()} · ${usd(o.price)}</small></div><button class="btn mini dl" data-id="${esc(o.build_id)}">Download</button></div>`; }).join("")}</div>
  <p class="fine">Need help installing? Read <a href="/how-to-paste-a-minecraft-schematic">how to paste a Minecraft schematic</a> or ask on <a href="https://discord.gg/57sGRQnecb">Discord</a>.</p>`;
  $$(".dl", el).forEach((b) => b.addEventListener("click", async () => {
    setBusy(b, true, "Preparing…");
    try { const { url } = await api("download", { build_id: b.dataset.id }); location.href = url; }
    catch (e) { toast(friendly(e), "err"); }
    setBusy(b, false);
  }));
}

// ------------------------------------------------------------------ SELLER DASHBOARD
async function compressImage(file) {
  if (!/^image\/(png|jpeg|webp)$/.test(file.type)) throw new Error(`${file.name}: only PNG, JPG or WebP images`);
  const bmp = await createImageBitmap(file);
  const scale = Math.min(1, 1920 / Math.max(bmp.width, bmp.height));
  const c = document.createElement("canvas"); c.width = Math.round(bmp.width * scale); c.height = Math.round(bmp.height * scale);
  c.getContext("2d").drawImage(bmp, 0, 0, c.width, c.height);
  const blob = await new Promise((r) => c.toBlob(r, "image/webp", 0.85));
  if (!blob) throw new Error("Could not process image " + file.name);
  return blob;
}
const rand = () => (crypto.randomUUID ? crypto.randomUUID() : String(Date.now()) + Math.random().toString(16).slice(2));
async function pageSell() {
  const el = $("#sell"); if (!el) return;
  if (!sb) return notConfigured(el);
  let p = await getProfile();
  if (!p) {
    el.innerHTML = `<div class="panel"><h2>Sell your Minecraft builds on FWL Studios</h2><p>Create a free freelancer account, submit your builds, and earn from every sale. We review every build before it goes live.</p>
      <div class="ctas"><a class="btn gold" href="/account?mode=register&next=/sell">Join as a freelancer</a><a class="btn line" href="${loginUrl("/sell")}">I have an account</a></div></div>`;
    return;
  }
  if (!p.confirmed) { el.innerHTML = `<div class="notice">Confirm your email to start selling. <button class="link" id="resend">Resend email</button></div>`; $("#resend").onclick = () => resendConfirm(p.email); return; }
  if (p.role === "buyer") {
    el.innerHTML = `<div class="panel"><h2>Become an FWL freelancer</h2><p>Sell your premade and exclusive builds to server owners and creators. You keep the majority of every sale; FWL Studios handles payments, delivery and support.</p><button class="btn gold" id="become">Become a seller</button></div>`;
    $("#become").onclick = async () => { const { error } = await sb.from("profiles").update({ role: "seller" }).eq("id", p.id); if (error) return toast(friendly(error), "err"); await getProfile(true); pageSell(); };
    return;
  }
  const [{ data: mine }, { data: bal }, { data: sales }] = await Promise.all([
    sb.from("builds").select(COLS + ",reject_reason,commission_pct").eq("seller_id", p.id).order("created_at", { ascending: false }),
    sb.rpc("seller_balances"),
    sb.from("orders").select("build_title,price,seller_share,status,created_at").eq("seller_id", p.id).eq("status", "paid").order("created_at", { ascending: false }).limit(50),
  ]);
  const me = (bal || []).find((r) => r.seller_id === p.id) || { earned: 0, paid_out: 0, balance: 0, sales: 0 };
  const statusTag = (s) => `<span class="st st-${s}">${{ pending: "In review", approved: "Live", rejected: "Changes needed", sold: "Sold", archived: "Hidden" }[s] || s}</span>`;
  el.innerHTML = `
  <div class="facts"><div><b>${me.sales}</b><span>sales</span></div><div><b>$${Number(me.earned).toFixed(2)}</b><span>earned</span></div><div><b>$${Number(me.paid_out).toFixed(2)}</b><span>paid out</span></div><div><b>$${Number(me.balance).toFixed(2)}</b><span>balance owed to you</span></div></div>
  <div class="dash">
  <section class="panel"><div class="phead"><h2>My builds</h2><button class="btn gold" id="new-build">+ Submit a build</button></div>
    ${(mine || []).length ? `<div class="tablewrap"><table><thead><tr><th>Build</th><th>Price</th><th>Status</th><th>Sales</th><th></th></tr></thead><tbody>
    ${mine.map((b) => `<tr><td><b>${esc(b.title)}</b>${b.status === "rejected" && b.reject_reason ? `<div class="reason">${esc(b.reject_reason)}</div>` : ""}</td><td>${usd(b.price)}</td><td>${statusTag(b.status)}</td><td>${b.sales_count}</td>
      <td class="acts">${["pending", "rejected", "approved"].includes(b.status) ? `<button class="link ed" data-id="${esc(b.id)}">Edit</button>` : ""}${b.status === "approved" ? `<a class="link" href="/shop/${esc(b.slug)}">View</a><button class="link hide" data-id="${esc(b.id)}">Hide</button>` : ""}${["pending", "rejected"].includes(b.status) && !b.sales_count ? `<button class="link del" data-id="${esc(b.id)}">Delete</button>` : ""}</td></tr>`).join("")}
    </tbody></table></div>` : `<p>You haven't submitted any builds yet.</p>`}
  </section>
  <section class="panel"><h2>Payout details</h2><form id="f-prof" class="form">
    <label>Display name<input name="display_name" value="${esc(p.display_name)}" required minlength="2" maxlength="40"></label>
    <label>PayPal email for payouts<input type="email" name="paypal_email" value="${esc(p.paypal_email || "")}" placeholder="you@paypal.com"></label>
    <label>Short bio<textarea name="bio" maxlength="500" rows="3">${esc(p.bio || "")}</textarea></label>
    <button class="btn" type="submit">Save</button></form>
    <h3>Recent sales</h3>${(sales || []).length ? `<ul class="sales">${sales.map((s) => `<li>${esc(s.build_title)} · $${Number(s.seller_share).toFixed(2)} <small>${new Date(s.created_at).toLocaleDateString()}</small></li>`).join("")}</ul>` : "<p>No sales yet.</p>"}
  </section></div>
  <dialog id="build-dlg" class="dlg"></dialog>`;
  $("#f-prof").addEventListener("submit", async (e) => {
    e.preventDefault(); const f = e.target;
    const { error } = await sb.from("profiles").update({ display_name: f.display_name.value.trim(), paypal_email: f.paypal_email.value.trim() || null, bio: f.bio.value.trim() || null }).eq("id", p.id);
    if (error) return toast(friendly(error), "err"); toast("Saved"); await getProfile(true);
  });
  $("#new-build").onclick = () => buildForm(p, null);
  $$(".ed", el).forEach((b) => b.addEventListener("click", () => buildForm(p, mine.find((x) => x.id === b.dataset.id))));
  $$(".hide", el).forEach((b) => b.addEventListener("click", async () => {
    if (!confirm("Hide this build from the shop? You can edit and resubmit it later.")) return;
    const { error } = await sb.from("builds").update({ status: "archived" }).eq("id", b.dataset.id); if (error) return toast(friendly(error), "err"); pageSell();
  }));
  $$(".del", el).forEach((b) => b.addEventListener("click", async () => {
    if (!confirm("Delete this build permanently?")) return;
    const { error } = await sb.from("builds").delete().eq("id", b.dataset.id); if (error) return toast(friendly(error), "err"); pageSell();
  }));
}
function opts(map, sel = []) { return Object.entries(map).map(([k, v]) => `<label class="tick"><input type="checkbox" value="${esc(k)}"${sel.includes(k) ? " checked" : ""}> ${esc(v)}</label>`).join(""); }
function buildForm(p, b) {
  const d = $("#build-dlg");
  const editing = !!b;
  d.innerHTML = `<form id="f-build" class="form" novalidate><div class="phead"><h2>${editing ? "Edit build" : "Submit a build"}</h2><button type="button" class="link" id="dlg-x" aria-label="Close">✕</button></div>
    ${editing && b.status === "approved" ? `<div class="notice">Saving changes sends this build back to review. It will be hidden until approved again.</div>` : ""}
    ${editing ? "" : `<label>Start from a most-wanted build <small>(optional, fills category, themes, size and a suggested price)</small><select id="idea"><option value="">Choose…</option></select></label>`}
    <label>Title<input name="title" required minlength="3" maxlength="80" value="${esc(b?.title || "")}" placeholder="e.g. Fairy Island Spawn"></label>
    <label>Short description <small>(shown on cards and Google, max 200)</small><input name="short_desc" maxlength="200" required value="${esc(b?.short_desc || "")}"></label>
    <label>Full description<textarea name="description" rows="6" maxlength="6000" required>${esc(b?.description || "")}</textarea></label>
    <div class="two"><label>Price (USD, 0 = free)<input name="price" type="number" min="0" max="10000" step="0.01" required value="${esc(b?.price ?? "")}"></label>
    <label>Old price for "Sale" <small>(optional)</small><input name="compare_price" type="number" min="0" max="10000" step="0.01" value="${esc(b?.compare_price ?? "")}"></label></div>
    <div class="two"><label>Category<select name="category" required>${Object.entries(CATEGORIES).map(([k, v]) => `<option value="${k}"${b?.category === k ? " selected" : ""}>${esc(v)}</option>`).join("")}</select></label>
    <label>Size <small>(e.g. 250x250)</small><input name="size" maxlength="40" value="${esc(b?.size || "")}"></label></div>
    <fieldset><legend>Themes</legend><div class="ticks" id="th">${opts(THEMES, b?.themes || [])}</div></fieldset>
    <fieldset><legend>Versions</legend><div class="ticks" id="vr">${opts(VERSIONS, b?.versions || [])}</div></fieldset>
    <label class="check"><input type="checkbox" name="exclusive"${b?.exclusive ? " checked" : ""}> <span><b>Exclusive</b>: sell only once, then it's removed from the shop</span></label>
    <label>Screenshots <small>(1–10 images, first one is the cover; PNG/JPG/WebP)</small><input type="file" name="images" accept="image/png,image/jpeg,image/webp" multiple ${editing ? "" : "required"}></label>
    ${editing && b.images?.length ? `<div class="curimgs">${b.images.map((u) => `<img src="${esc(u)}" alt="">`).join("")}<small>Upload new screenshots to replace these.</small></div>` : ""}
    <label>Build file <small>(.zip, .schem, .schematic, .litematic or .mcworld, max 50 MB)</small><input type="file" name="file" accept=".zip,.schem,.schematic,.litematic,.mcworld,.nbt" ${editing ? "" : "required"}></label>
    <label class="check"><input type="checkbox" name="rights" required> I made this build (or own the rights) and it contains no stolen work.</label>
    <div class="progress" hidden><div></div></div>
    <button class="btn gold block" type="submit">${editing ? "Save and resubmit" : "Submit for review"}</button>
    <div id="build-msg" class="authmsg" role="alert"></div></form>`;
  d.showModal();
  $("#dlg-x").onclick = () => d.close();
  const f = $("#f-build");
  const ideaSel = $("#idea", f);
  if (ideaSel) {
    fetch("/build-ideas.json").then((r) => (r.ok ? r.json() : [])).then((ideas) => {
      ideaSel.insertAdjacentHTML("beforeend", ideas.filter((i) => CATEGORIES[i.category]).map((i) => `<option value="${esc(i.key)}">${esc(i.title)}</option>`).join(""));
      ideaSel.onchange = () => {
        const i = ideas.find((x) => x.key === ideaSel.value); if (!i) return;
        f.category.value = i.category; f.size.value = i.size; f.price.value = i.price;
        if (!f.title.value) f.title.placeholder = "e.g. " + i.title;
        $$("#th input", f).forEach((c) => { c.checked = i.themes.includes(c.value); });
      };
    }).catch(() => {});
  }
  const bar = $(".progress", f);
  const step = (pct) => { bar.hidden = false; bar.firstElementChild.style.width = pct + "%"; };
  f.addEventListener("submit", async (e) => {
    e.preventDefault();
    const m = $("#build-msg"); m.className = "authmsg bad"; m.textContent = "";
    if (!f.checkValidity()) { const bad = $$("input,textarea,select", f).find((i) => !i.checkValidity()); m.textContent = bad ? (bad.validationMessage || "Please check this field.") : "Please fill in all fields."; bad && bad.focus(); return; }
    const price = Math.round(Number(f.price.value) * 100) / 100;
    const cmp = f.compare_price.value ? Math.round(Number(f.compare_price.value) * 100) / 100 : null;
    if (cmp !== null && cmp <= price) { m.textContent = "Old price must be higher than the price."; return; }
    const imgs = [...f.images.files]; const file = f.file.files[0];
    if (imgs.length > 10) { m.textContent = "Maximum 10 screenshots."; return; }
    if (file && file.size > 50 * 1024 * 1024) { m.textContent = "The build file is larger than 50 MB. Compress it or split it."; return; }
    if (file && !/\.(zip|schem|schematic|litematic|mcworld|nbt)$/i.test(file.name)) { m.textContent = "Unsupported file type."; return; }
    const btn = $("button[type=submit]", f); setBusy(btn, true, "Uploading…");
    try {
      const row = {
        title: f.title.value.trim(), short_desc: f.short_desc.value.trim(), description: f.description.value.trim(), price, compare_price: cmp,
        category: f.category.value, size: f.size.value.trim(), exclusive: f.exclusive.checked,
        themes: $$("#th input:checked", f).map((i) => i.value), versions: $$("#vr input:checked", f).map((i) => i.value),
      };
      const total = imgs.length + (file ? 1 : 0); let done = 0;
      if (imgs.length) {
        const urls = [];
        for (const im of imgs) {
          const blob = await compressImage(im);
          const path = `${p.id}/${rand()}.webp`;
          const { error } = await sb.storage.from("build-images").upload(path, blob, { contentType: "image/webp", cacheControl: "31536000" });
          if (error) throw error;
          urls.push(sb.storage.from("build-images").getPublicUrl(path).data.publicUrl);
          step(Math.round(++done / total * 100));
        }
        row.images = urls;
      }
      if (file) {
        const ext = file.name.split(".").pop().toLowerCase();
        const path = `${p.id}/${rand()}.${ext}`;
        const { error } = await sb.storage.from("build-files").upload(path, file, { contentType: "application/octet-stream" });
        if (error) throw error;
        row.file_path = path; step(Math.round(++done / total * 100));
      }
      let id = b?.id;
      if (editing) { const { error } = await sb.from("builds").update(row).eq("id", b.id); if (error) throw error; }
      else { const { data, error } = await sb.from("builds").insert(row).select("id").single(); if (error) throw error; id = data.id; }
      api("notify_submitted", { build_id: id }).catch(() => {});
      d.close(); toast("Submitted! We'll email you when it's reviewed."); pageSell();
    } catch (err) { m.textContent = friendly(err); setBusy(btn, false); }
  });
}

// ------------------------------------------------------------------ ADMIN
async function pageAdmin() {
  const el = $("#admin"); if (!el) return;
  if (!sb) return notConfigured(el);
  const p = await getProfile();
  if (!p) { location.href = loginUrl(); return; }
  if (p.role !== "admin") { el.innerHTML = `<div class="notice">This page is for the FWL Studios owner.</div>`; return; }
  const tab = qs("tab") || "review";
  const tabs = { review: "To review", builds: "All builds", orders: "Orders", payouts: "Sellers & payouts", users: "Users" };
  el.innerHTML = `<nav class="atabs">${Object.entries(tabs).map(([k, v]) => `<a href="?tab=${k}"${k === tab ? ' class="on"' : ""}>${v}<span class="cnt" id="cnt-${k}"></span></a>`).join("")}</nav><div id="atab"></div>`;
  const box = $("#atab");
  const { count: pend } = await sb.from("builds").select("id", { count: "exact", head: true }).eq("status", "pending");
  if (pend) $("#cnt-review").textContent = pend;
  if (tab === "review") return adminReview(box);
  if (tab === "builds") return adminBuilds(box);
  if (tab === "orders") return adminOrders(box);
  if (tab === "payouts") return adminPayouts(box);
  if (tab === "users") return adminUsers(box);
}
async function adminReview(box) {
  const { data } = await sb.from("builds").select(COLS + ",commission_pct").eq("status", "pending").order("updated_at", { ascending: true });
  if (!data || !data.length) { box.innerHTML = `<div class="empty"><h2>All caught up</h2><p>No builds waiting for review.</p></div>`; return; }
  box.innerHTML = data.map((b) => `<article class="review" data-id="${esc(b.id)}">
    <div class="rimgs">${(b.images || []).map((u) => `<a href="${esc(u)}" target="_blank" rel="noopener"><img src="${esc(u)}" alt=""></a>`).join("") || "<p>No screenshots</p>"}</div>
    <div class="rinfo"><h2>${esc(b.title)}</h2><p class="by">by <b>${esc(b.seller_name)}</b> · ${esc(CATEGORIES[b.category] || b.category)} · ${usd(b.price)}${b.compare_price ? ` (was ${usd(b.compare_price)})` : ""}${b.exclusive ? " · <b>Exclusive</b>" : ""}</p>
    <p><b>${esc(b.short_desc)}</b></p><div class="desc">${esc(b.description).replace(/\n/g, "<br>")}</div>
    <p class="fine">Themes: ${esc((b.themes || []).join(", ") || "-")} · Versions: ${esc((b.versions || []).join(", ") || "-")} · Size: ${esc(b.size || "-")}</p>
    <button class="btn line mini dlf" data-id="${esc(b.id)}">Download file to check</button>
    <div class="rform"><label>FWL commission %<input type="number" class="comm" min="0" max="100" value="${esc(b.commission_pct ?? 30)}"></label>
    <label class="check"><input type="checkbox" class="feat"> Featured</label>
    <button class="btn gold ok">Approve</button>
    <input class="why" placeholder="Reason if rejecting (sent to the builder)" maxlength="1000"><button class="btn line no">Reject</button></div></div></article>`).join("");
  $$(".review", box).forEach((r) => {
    const id = r.dataset.id;
    $(".dlf", r).onclick = async (e) => { try { const { url } = await api("download", { build_id: id }); window.open(url, "_blank"); } catch (err) { toast(friendly(err), "err"); } };
    $(".ok", r).onclick = async (e) => {
      setBusy(e.target, true);
      try { await api("review_build", { build_id: id, decision: "approve", commission_pct: Number($(".comm", r).value), featured: $(".feat", r).checked }); toast("Approved. The builder was emailed."); r.remove(); }
      catch (err) { toast(friendly(err), "err"); setBusy(e.target, false); }
    };
    $(".no", r).onclick = async (e) => {
      const reason = $(".why", r).value.trim(); if (reason.length < 3) { toast("Write a reason for the builder.", "err"); $(".why", r).focus(); return; }
      setBusy(e.target, true);
      try { await api("review_build", { build_id: id, decision: "reject", reason }); toast("Rejected. The builder was emailed."); r.remove(); }
      catch (err) { toast(friendly(err), "err"); setBusy(e.target, false); }
    };
  });
}
async function adminBuilds(box) {
  const { data } = await sb.from("builds").select(COLS + ",commission_pct").order("created_at", { ascending: false }).limit(1000);
  box.innerHTML = `<div class="tablewrap"><table><thead><tr><th>Build</th><th>Seller</th><th>Price</th><th>Status</th><th>Sales</th><th>Comm.</th><th>Featured</th><th></th></tr></thead><tbody>
  ${(data || []).map((b) => `<tr data-id="${esc(b.id)}"><td><a href="/shop/${esc(b.slug)}">${esc(b.title)}</a></td><td>${esc(b.seller_name)}</td><td>${usd(b.price)}</td><td><span class="st st-${esc(b.status)}">${esc(b.status)}</span></td><td>${b.sales_count}</td>
  <td><input type="number" class="comm" min="0" max="100" value="${esc(b.commission_pct)}" style="width:64px"></td><td><input type="checkbox" class="feat"${b.featured ? " checked" : ""}></td>
  <td class="acts">${b.status === "approved" ? `<button class="link un">Unpublish</button>` : ""}${["archived", "rejected"].includes(b.status) ? `<button class="link re">Publish</button>` : ""}</td></tr>`).join("")}</tbody></table></div>`;
  $$("tr[data-id]", box).forEach((tr) => {
    const id = tr.dataset.id;
    const upd = async (patch, msg) => { const { error } = await sb.from("builds").update(patch).eq("id", id); if (error) toast(friendly(error), "err"); else { toast(msg); } };
    $(".comm", tr).onchange = (e) => { const v = Number(e.target.value); if (!Number.isInteger(v) || v < 0 || v > 100) return toast("0–100", "err"); upd({ commission_pct: v }, "Commission saved"); };
    $(".feat", tr).onchange = (e) => upd({ featured: e.target.checked }, "Saved");
    $(".un", tr) && ($(".un", tr).onclick = async () => { await upd({ status: "archived" }, "Unpublished"); adminBuilds(box); });
    $(".re", tr) && ($(".re", tr).onclick = async () => { await upd({ status: "approved", reject_reason: null }, "Published"); adminBuilds(box); });
  });
}
async function adminOrders(box) {
  const { data } = await sb.from("orders").select("created_at,buyer_email,build_title,price,seller_share,status,paypal_order_id").order("created_at", { ascending: false }).limit(500);
  const revenue = (data || []).filter((o) => o.status === "paid").reduce((s, o) => s + Number(o.price), 0);
  const fwl = (data || []).filter((o) => o.status === "paid").reduce((s, o) => s + Number(o.price) - Number(o.seller_share), 0);
  box.innerHTML = `<div class="facts"><div><b>${(data || []).length}</b><span>orders</span></div><div><b>$${revenue.toFixed(2)}</b><span>revenue</span></div><div><b>$${fwl.toFixed(2)}</b><span>FWL commission</span></div></div>
  <div class="tablewrap"><table><thead><tr><th>Date</th><th>Buyer</th><th>Build</th><th>Price</th><th>Seller share</th><th>Status</th><th>PayPal</th></tr></thead><tbody>
  ${(data || []).map((o) => `<tr><td>${new Date(o.created_at).toLocaleString()}</td><td>${esc(o.buyer_email)}</td><td>${esc(o.build_title)}</td><td>${usd(o.price)}</td><td>$${Number(o.seller_share).toFixed(2)}</td><td>${esc(o.status)}</td><td>${esc(o.paypal_order_id || "-")}</td></tr>`).join("")}</tbody></table></div>`;
}
async function adminPayouts(box) {
  const { data } = await sb.rpc("seller_balances");
  box.innerHTML = `<p class="fine">Pay sellers manually on PayPal, then record the payout here so balances stay correct.</p><div class="tablewrap"><table><thead><tr><th>Seller</th><th>PayPal</th><th>Sales</th><th>Earned</th><th>Paid</th><th>Owed</th><th>Record payout</th></tr></thead><tbody>
  ${(data || []).map((s) => `<tr data-id="${esc(s.seller_id)}"><td>${esc(s.display_name)}<br><small>${esc(s.email)}</small></td><td>${esc(s.paypal_email || "not set")}</td><td>${s.sales}</td><td>$${Number(s.earned).toFixed(2)}</td><td>$${Number(s.paid_out).toFixed(2)}</td><td><b>$${Number(s.balance).toFixed(2)}</b></td>
  <td><input type="number" class="amt" min="0.01" step="0.01" value="${Number(s.balance) > 0 ? Number(s.balance).toFixed(2) : ""}" style="width:90px"> <input class="note" placeholder="Note" maxlength="300" style="width:120px"> <button class="btn mini pay"${Number(s.balance) > 0 ? "" : " disabled"}>Paid</button></td></tr>`).join("")}</tbody></table></div>`;
  $$("tr[data-id]", box).forEach((tr) => {
    const b = $(".pay", tr); if (!b) return;
    b.onclick = async () => {
      const amount = Math.round(Number($(".amt", tr).value) * 100) / 100;
      if (!(amount > 0)) return toast("Enter an amount", "err");
      if (!confirm(`Record a payout of $${amount.toFixed(2)}? Do this only after you sent the money.`)) return;
      const { error } = await sb.from("payouts").insert({ seller_id: tr.dataset.id, amount, note: $(".note", tr).value.trim() || null });
      if (error) return toast(friendly(error), "err"); toast("Payout recorded"); adminPayouts(box);
    };
  });
}
async function adminUsers(box) {
  const { data } = await sb.from("profiles").select("id,email,display_name,role,created_at").order("created_at", { ascending: false }).limit(1000);
  box.innerHTML = `<div class="tablewrap"><table><thead><tr><th>Name</th><th>Email</th><th>Joined</th><th>Role</th></tr></thead><tbody>
  ${(data || []).map((u) => `<tr data-id="${esc(u.id)}"><td>${esc(u.display_name)}</td><td>${esc(u.email)}</td><td>${new Date(u.created_at).toLocaleDateString()}</td>
  <td><select class="role">${["buyer", "seller", "admin"].map((r) => `<option${u.role === r ? " selected" : ""}>${r}</option>`).join("")}</select></td></tr>`).join("")}</tbody></table></div>`;
  $$("tr[data-id]", box).forEach((tr) => {
    $(".role", tr).onchange = async (e) => {
      if (e.target.value === "admin" && !confirm("Give this user full admin access?")) { adminUsers(box); return; }
      const { error } = await sb.from("profiles").update({ role: e.target.value }).eq("id", tr.dataset.id);
      if (error) { toast(friendly(error), "err"); adminUsers(box); } else toast("Role updated");
    };
  });
}

// ------------------------------------------------------------------ boot
const PAGES = { shop: pageShop, product: pageProduct, build: pageBuildFallback, cart: pageCart, account: pageAccount, purchases: pagePurchases, sell: pageSell, admin: pageAdmin };
updateCartBadge();
navUser().catch(() => {});
document.addEventListener("click", (e) => {
  const t = e.target.closest(".navcart, [data-open-cart]");
  if (!t || PAGE === "cart") return;
  e.preventDefault(); openDrawer();
});
window.addEventListener("storage", (e) => { if (e.key === CART_KEY) { updateCartBadge(); syncAddButtons(); } });
(PAGES[PAGE] || (async () => {}))().catch((e) => { console.error(e); toast(friendly(e), "err"); });
