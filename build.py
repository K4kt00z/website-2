#!/usr/bin/env python3
"""Generates index.html and one page per project from the PROJECTS list below.

Edit the data here, then run `python3 build.py`. The output is plain static HTML.
"""
from html import escape
from pathlib import Path

GITHUB = "https://github.com/K4kt00z"
HANDLE = "K4kt00z"

PROJECTS = [
    {
        "slug": "wifang",
        "repo": "wifit3",
        "art": "wifang",
        "name": "wifang",
        "tagline": "A standalone Wi-Fi auditor with its own userland drivers for 22 USB chipsets, plus PCIe/M.2 cards on Linux.",
        "facts": [("Language", "Python"), ("Interface", "Textual TUI"), ("Runs on", "Linux, macOS, Windows (USB)"), ("Licence", "GPL-2.0")],
        "tags": ["Python", "PyUSB", "802.11", "Textual"],
        "body": [
            ("What it is", [
                "wifang is an 802.11 auditing tool that talks to the Wi-Fi adapter directly. For USB dongles it is a userland "
                "stack: the chip drivers are Python ports of the Linux kernel and vendor drivers, speaking to the hardware over "
                "PyUSB. That means no kernel driver versions to fight and no Windows NDIS, and the same code runs on all three "
                "desktop systems.",
                "For built-in PCIe and M.2 cards (MediaTek MT7921/MT7922) it rides the in-kernel driver instead, through "
                "<code>nl80211</code> and raw <code>AF_PACKET</code> sockets. It grew out of a Linux-focused port of wifit3.",
            ]),
            ("Reconnaissance", [[
                "Captures across several adapters at once, splitting the 2.4 and 5 GHz channel hopping between them; one card can be dedicated to injection.",
                "Live scanner with signal strength, cipher suites and WPA3/SAE transition modes.",
                "Fingerprints vendors and device types, and reads router make and model out of WPS beacons.",
                "Reveals hidden networks by matching their BSSIDs with visible sibling networks on the same AP.",
            ]]),
            ("Attacks and captures", [[
                "WPA/WPA2 handshakes, passive or with targeted deauthentication, checked for crackable pairs and exported as <code>.pcap</code> and <code>.hc22000</code>.",
                "PMKID harvesting, active and passive.",
                "Evil twin that clones an AP and moves clients off it (CSA, BTM, deauth) to capture a WPA3 downgrade handshake.",
                "WPS: Pixie Dust in two modes, push-button capture of the plaintext PSK, and a resumable PIN brute force that watches for AP lockouts.",
                "WEP in pure Python: ARP replay, ChopChop, fake authentication and PTW key recovery.",
            ]]),
            ("How it is built", [
                "Each chip lives in its own package (transport, firmware upload, MAC/PHY port, channel tuning, RX and TX descriptors) "
                "behind a common driver interface. A generic engine below the app handles 802.11 frame parsing, device discovery and "
                "channel hopping, and the test suite runs without any hardware, with USB mocked out.",
            ]),
        ],
        "code": "uv sync --group dev\nuv run wifang",
    },
    {
        "slug": "techscan",
        "repo": "rust-searchengine",
        "art": "techscan",
        "name": "techscan",
        "tagline": "A web crawler and search engine in Rust that indexes what websites are built with.",
        "facts": [("Language", "Rust"), ("Storage", "SQLite + FTS5"), ("Interfaces", "CLI, web UI, JSON API, TUI"), ("Licence", "GPL-3.0")],
        "tags": ["Rust", "axum", "SQLite", "ratatui"],
        "body": [
            ("What it is", [
                "techscan crawls the web site by site and stores each one with its technology stack: CMS, JavaScript and web "
                "frameworks, UI kits, servers, CDNs, hosting, analytics and tag managers, with versions where they can be detected. "
                "You then search by stack, by text, or both.",
                "It ships with about 7,700 technology fingerprints converted from the Wappalyzer format, plus its own rules, and "
                "follows <code>implies</code> and <code>excludes</code> so WordPress also reports PHP and MySQL.",
            ]),
            ("Crawling", [[
                "Polite by default: reads <code>robots.txt</code>, honours <code>Crawl-delay</code>, fetches a few pages per site one at a time.",
                "Merges detections across pages, so analytics that only load on <code>/about</code> still count.",
                "Many sites in parallel; the frontier lives in SQLite, so a stopped crawl resumes where it left off.",
            ]]),
            ("Searching", [
                "A small query language: <code>tech:react@18</code>, <code>cat:cms</code>, <code>site:</code>, <code>lang:</code>, negation and "
                "free text ranked with BM25. Results come with facets, so <code>tech:shopify</code> also tells you what Shopify stores "
                "tend to pair it with. The same search is available from an axum web UI, a JSON API and a ratatui terminal app.",
            ]),
        ],
        "code": "techscan crawl wordpress.org vuejs.org svelte.dev -n 200\ntechscan search 'tech:wordpress@6 -tech:jquery'\ntechscan serve    # http://127.0.0.1:8080",
    },
    {
        "slug": "comet",
        "repo": "comet",
        "art": "comet",
        "name": "Comet Client",
        "tagline": "A client-side utility mod for Minecraft 1.21.1 on NeoForge, with 60 modules and its own pathfinder.",
        "facts": [("Language", "Java 21"), ("Loader", "NeoForge 1.21.1"), ("Modules", "60 in six categories"), ("Licence", "GPL-3.0")],
        "tags": ["Java", "NeoForge", "Mixin", "A*"],
        "body": [
            ("What it is", [
                "Comet is a utility client for NeoForge, written from scratch. It has 60 modules across combat, movement, player, "
                "render, world and misc, each with its own settings, a click GUI with search and inline key binds, a HUD, "
                "chat commands with tab completion, config profiles and a friends list.",
            ]),
            ("Pathfinder", [
                "<code>.goto</code> plans a route with an incremental A* search, spread over several ticks so the game never freezes, "
                "and walks it: sprinting in eight directions, jumping, dropping off ledges, swimming, climbing ladders and avoiding "
                "lava and cactus. It can tunnel and dig with the best tool, bridge gaps and pillar up, and never opens a hole that "
                "would let water, lava or sand in. Goals beyond the loaded chunks are reached in legs.",
                "<code>.mine diamond 16</code> builds on it: scan the loaded chunks, tunnel to the nearest ore, mine it, pick up the drop, repeat.",
            ]),
            ("Errands", [[
                "Auto Smelt: mark an input chest, an output chest and optionally furnaces, then it shares ores and just enough fuel between every furnace in range and collects the results until the chest is empty.",
                "Villager Trader: walks between chests and villagers and runs trades for you.",
                "Both save their setup per world, so they survive a restart.",
            ]]),
        ],
        "code": ".goto 120 64 -300\n.mine diamond 16\n.smelt input   # look at a chest first\n.smelt start",
    },
    {
        "slug": "enchant-crack",
        "repo": "enchant-crack",
        "art": "enchant",
        "name": "Enchant Cracker",
        "tagline": "A client-only Minecraft mod that cracks the enchanting table's hidden seed and plans the enchantments you ask for.",
        "facts": [("Language", "Java 21"), ("Loader", "NeoForge 1.21.1"), ("Server side", "Nothing needed, joins vanilla"), ("Licence", "AGPL-3.0")],
        "tags": ["Java", "NeoForge", "RNG", "LattiCG"],
        "body": [
            ("What it is", [
                "Enchanting in Minecraft looks random but comes from a seed and your player's random number generator on the server. "
                "This mod models the enchanting table exactly, recovers both, and tells you the steps to get what you want: how many "
                "items to throw, which slot to burn on a dummy enchant, and which slot gives the result.",
            ]),
            ("Cracking", [[
                "Vanilla servers only send 16 of the seed's 32 bits, so the other 65,536 candidates are searched in a few milliseconds from what the table shows.",
                "If a server sends fake bits, it notices after two contradictions and falls back to searching all 4 billion seeds.",
                "The player RNG is recovered from the flight directions of 8 thrown items, solved with LattiCG in a couple of seconds, or from two enchants in a row.",
            ]]),
            ("Planning and guarding", [
                "<code>/enchcrack want diamond_sword with sharpness 5 with unbreaking 3</code> finds the plan with the fewest throws, "
                "then the lowest level cost, and carries out the throws for you. While the RNG is known, an RNG guard blocks your own "
                "actions that would advance it (sprinting, eating, dropping items) and marks it uncertain after things you can't avoid, "
                "like taking damage.",
                "The simulator is checked against the real game: tests start a headless server, build real bookshelves and confirm "
                "every predicted cost, hint and enchantment. It also detects Paper-based servers, whose shared RNG makes prediction impossible.",
            ]),
        ],
        "code": "/enchcrack rng throw\n/enchcrack want diamond_sword with sharpness 5 with unbreaking 3\n\n1. Throw 11 items.\n2. Enchant any other item in slot 1 (it only advances the seed).\n3. Enchant the Book in slot 2 with 15 bookshelves (19 levels).",
    },
    {
        "slug": "wardrive",
        "repo": "wardrive",
        "art": "wardrive",
        "name": "wardrive",
        "tagline": "Logs the Wi-Fi networks an Android phone sees, with GPS, to WiGLE CSV files. Runs in Termux, no root.",
        "facts": [("Language", "Rust"), ("Runs on", "Android, in Termux"), ("Output", "WiGLE CSV 1.6"), ("Network", "Offline unless SSH sync is on")],
        "tags": ["Rust", "Termux", "GPS", "WiGLE"],
        "body": [
            ("What it is", [
                "A small Rust tool for wardriving with a phone. It reads Android's scan results through Termux:API, pairs each access "
                "point with a GPS fix taken within 10 seconds of hearing it, and writes WiGLE-format CSV. Optionally it copies each "
                "file to your own server over SSH while you drive; without those flags it never touches the network.",
            ]),
            ("Details that matter on the road", [[
                "An AP gets a new row only when it is heard stronger than before, so the last row per MAC is the closest you got to it.",
                "Rows are written and flushed one at a time: a crash loses at most one row.",
                "Holds a wake lock, and stops cleanly on Ctrl-C, SIGTERM or the Termux session closing, with a final sync.",
                "Restarts the GPS keep-alive only when fixes go stale.",
            ]]),
            ("Touch interface", [
                "<code>wardrive --tui</code> is a full-screen view for a phone held in portrait: GPS state, AP counts, scan age and "
                "sync state at the top, then the live list with signal bars and open networks highlighted. Sort, filter, pause, "
                "sync and quit are all buttons; tap an AP for its details and where it was strongest.",
            ]),
        ],
        "code": "pkg install rust termux-api openssh git\ncargo build --release\n./target/release/wardrive --tui",
    },
    {
        "slug": "bluemap-scrape",
        "repo": "bluemap-scrape",
        "art": "bluemap",
        "name": "bluemap-scrape",
        "tagline": "Downloads BlueMap web maps of Minecraft servers and decodes their tiles into block positions, spawners and chests.",
        "facts": [("Language", "Python 3.9+"), ("Dependencies", "None (Pillow optional)"), ("Interfaces", "CLI and library"), ("Licence", "GPL-3.0")],
        "tags": ["Python", "BlueMap", "Minecraft", "File formats"],
        "body": [
            ("What it is", [
                "BlueMap renders a Minecraft world into a 3D web map. bluemap-scrape downloads such a map and decodes its hires "
                "tiles (BlueMap's <code>.prbm</code> format) back into a list of block faces: world position, texture, direction, "
                "sky light and block light. From that you can count exposed ores, find lit rooms with no sky light, or list every "
                "spawner and chest the map shows.",
            ]),
            ("Downloading only what exists", [
                "Instead of probing the whole grid, the scraper walks down BlueMap's lowres pyramid: each lowres tile marks which "
                "tiles one level below were rendered, so every hires tile can be predicted before it is requested. On the official "
                "demo map that was exact, with no tiles missed and no requests wasted.",
                "Downloads keep BlueMap's own layout, resume where they stopped, and can be limited to an area (<code>--bbox</code>), "
                "to lowres only, or to the N tiles nearest the spawn, with worker and delay settings to stay polite to the server.",
            ]),
            ("Spawners and containers", [[
                "While downloading, every tile is checked for spawners and trial spawners, written to <code>spawners.csv</code>.",
                "Chests, barrels, shulker boxes, hoppers, furnaces and other containers go to <code>containers.csv</code>, with double chests and shulker colours marked.",
                "Separate runs add up, and <code>bluemap-scrape find</code> rebuilds both lists from tiles already on disk.",
                "What it can't see: chest contents and spawner mob types, which BlueMap doesn't store, and most of the overworld below y=55, which BlueMap's cave removal drops.",
            ]]),
            ("Decoding", [
                "BlueMap writes each face as two triangles; the decoder pairs them back into quads and finds the block that owns "
                "each face from its centre and normal. That is exact for full cubes. It follows BlueMap's own writer and the web "
                "app's loader, and works as a library as well as a CLI.",
            ]),
        ],
        "code": "pip install -e .\nbluemap-scrape download https://example.org/bluemap/ --map overworld --bbox -1000 -1000 1000 1000\nbluemap-scrape decode tiles/0/**/*.prbm --textures textures.json --texture '_ore$' --unique-blocks --format summary",
    },
    {
        "slug": "mdm-flatpak",
        "repo": "mdm-flatpak",
        "art": "mdm",
        "name": "mdm-flatpak",
        "tagline": "Flatpak packaging for Mister Download Manager, built from source with working browser integration.",
        "facts": [("Packages", "Mister Download Manager 0.5.2"), ("Runtime", "GNOME 51"), ("Arch", "x86_64"), ("Licence", "AGPL-3.0 (packaging)")],
        "tags": ["Flatpak", "Linux", "Rust", "Packaging"],
        "body": [
            ("What it is", [
                "Mister Download Manager is a GPL-3.0 download manager written in Rust. This repo packages it as a Flatpak. "
                "There are two manifests: one builds from source at the <code>v0.5.2</code> tag, offline, with about 1,000 crates "
                "listed from upstream's <code>Cargo.lock</code>; the other repackages the official release tarball, pinned by its "
                "SHA-256, and builds in a minute.",
            ]),
            ("Browser integration through the sandbox", [
                "MDM's browser extension talks to the app through a native messaging host that the browser starts itself, outside "
                "any sandbox. A roughly 70-line patch makes that work in a Flatpak:",
                [
                    "The helper writes a launcher script to a path that is the same inside and outside the sandbox, and the browser's host manifest names it.",
                    "Manifests for Chromium-based browsers go to the host's <code>~/.config</code>, not the app's own.",
                    "The sandbox gets write access to just the native messaging folders of Firefox, LibreWolf, Chrome, Chromium, Edge, Brave and Vivaldi, never the browser profiles.",
                ],
                "If MDM isn't running when a download arrives, the helper starts it. The patch does nothing outside a Flatpak and is meant to go upstream.",
            ]),
            ("Fitting in with Flatpak", [[
                "Permissions are kept narrow and each one is justified: network, display, sound, <code>~/Downloads</code>, notifications, tray icon and staying awake during downloads.",
                "MDM's self-updater would try to replace files in the read-only <code>/app</code>; a tiny <code>pacman</code> stand-in makes it hand updates to <code>flatpak update</code>.",
                "Both manifests carry data for flatpak-external-data-checker, so new upstream versions are picked up.",
            ]]),
            ("Tested", [
                "Both manifests build. The source build passes <code>desktop-file-validate</code> and <code>appstreamcli validate</code>, "
                "downloads a 48 MB file with a matching SHA-256, starts its GUI with no errors, and a scripted browser exchanged real "
                "native messaging frames with it, including starting MDM when it was closed.",
            ]),
        ],
        "code": "flatpak-builder --user --install --force-clean --install-deps-from=flathub build-dir io.github.anefzaoui.MisterDownloadManager.yml\nflatpak run io.github.anefzaoui.MisterDownloadManager",
    },
]

GH_ICON = '<svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>'


def page(title, desc, body, current=""):
    nav_cur = ' aria-current="page"' if current == "home" else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Inter+Tight:wght@300;400;500;600&family=JetBrains+Mono&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="index.html">{HANDLE}<span>.</span></a>
<nav class="nav"><a href="index.html#work"{nav_cur}>Projects</a><a href="{GITHUB}">GitHub</a></nav>
</div></header>
{body}
<footer class="foot"><div class="wrap"><span>{HANDLE}</span><a href="{GITHUB}">github.com/{HANDLE}</a></div></footer>
<script src="art.js"></script>
<script src="copy.js"></script>
</body>
</html>
"""


def render_block(block):
    if isinstance(block, list):
        return "<ul>" + "".join(f"<li>{item}</li>" for item in block) + "</ul>"
    return f"<p>{block}</p>"


def card(p, wide=False):
    tags = "".join(f'<span class="tag">{escape(t)}</span>' for t in p["tags"])
    cls = "card wide" if wide else "card"
    return (f'<a class="{cls}" href="{p["slug"]}.html"><div class="art" data-art="{p["art"]}"></div>'
            f'<div class="body"><h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p><div class="tags">{tags}</div></div></a>')


def index():
    cards = card(PROJECTS[0], wide=True) + "".join(card(p) for p in PROJECTS[1:])
    body = f"""<main>
<section class="band"><div class="wrap hero">
<div>
<h1>Hi, I'm {HANDLE}.</h1>
<p class="lede">I build tools that sit close to the hardware or deep inside a game: Wi-Fi drivers rewritten in userland Python, Rust programs for crawling the web and mapping networks from a phone, Minecraft mods and map tools that dig into the game's internals, and Linux packaging.</p>
</div>
<div class="facts">
<div class="fact"><b>25</b><span>Wi-Fi chipsets driven by wifang</span></div>
<div class="fact"><b>7,700</b><span>technologies techscan detects</span></div>
<div class="fact"><b>60</b><span>modules in Comet Client</span></div>
</div>
</div></section>
<section class="band" id="work" style="padding-top:0;padding-bottom:clamp(48px,6vw,96px)"><div class="wrap">
<h2>Projects</h2>
<div class="grid">{cards}</div>
</div></section>
</main>"""
    return page(f"{HANDLE}: projects", "Projects by " + HANDLE + ": Wi-Fi tools, a Rust search engine, Minecraft mods and Linux packaging.", body, "home")


def project(i, p):
    prev_p, next_p = PROJECTS[i - 1], PROJECTS[(i + 1) % len(PROJECTS)]
    url = f"{GITHUB}/{p['repo']}"
    prose = "".join(f"<h2>{escape(h)}</h2>" + "".join(render_block(b) for b in blocks) for h, blocks in p["body"])
    prose += f"<h2>Try it</h2><pre><code>{escape(p['code'])}</code></pre>"
    facts = "".join(f"<div><dt>{escape(k)}</dt><dd>{escape(v)}</dd></div>" for k, v in p["facts"])
    facts += f'<div><dt>Repository</dt><dd><a href="{url}">K4kt00z/{p["repo"]}</a></dd></div>'
    body = f"""<main>
<section class="band" style="padding-bottom:28px"><div class="wrap">
<a class="back" href="index.html#work">&larr; All projects</a>
<div class="phead">
<div><h1>{escape(p['name'])}</h1><p class="lede">{escape(p['tagline'])}</p></div>
<a class="btn" href="{url}">{GH_ICON}View on GitHub</a>
</div>
</div></section>
<section class="wrap"><div class="plate art" data-art="{p['art']}"></div></section>
<section class="band"><div class="wrap cols">
<article class="prose">{prose}</article>
<aside class="side"><dl>{facts}</dl><a class="btn" href="{url}">{GH_ICON}Source code</a></aside>
</div></section>
<nav class="wrap pager" aria-label="More projects">
<a href="{prev_p['slug']}.html"><span>Previous</span>{escape(prev_p['name'])}</a>
<a href="{next_p['slug']}.html"><span>Next</span>{escape(next_p['name'])}</a>
</nav>
</main>"""
    return page(f"{p['name']} by {HANDLE}", p["tagline"], body)


if __name__ == "__main__":
    out = Path(__file__).parent
    (out / "index.html").write_text(index())
    for i, p in enumerate(PROJECTS):
        (out / f"{p['slug']}.html").write_text(project(i, p))
    print("wrote index.html and", len(PROJECTS), "project pages")
