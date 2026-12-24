<div align="center">

<a href="https://stevensun1005.github.io/travel-plan/demo/"><img src="docs/assets/banner.png" alt="travel-plan: turn places you want to go and a pile of screenshots into a trip page two people choose together" width="100%"></a>

[![Checks](https://github.com/stevensun1005/travel-plan/actions/workflows/check.yml/badge.svg)](https://github.com/stevensun1005/travel-plan/actions/workflows/check.yml)
![Buildless](https://img.shields.io/badge/build-zero-326b74)
![Maps](https://img.shields.io/badge/maps-real_roads-d49c56)
![Budget](https://img.shields.io/badge/budget-interactive-6d8c64)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-153b3d)](LICENSE)

[**Oʻahu demo →**](https://stevensun1005.github.io/travel-plan/demo/?lang=en) · [**Costa Rica demo →**](https://stevensun1005.github.io/travel-plan/costa-rica/?lang=en) · [Install in one message](#install-in-one-message) · [中文](README.md)

</div>

---

Trip planning starts out scattered: an old PDF, a few flight screenshots, saved places, and the things you only said once in a chat, like "not too rushed", "don't blow the budget", "she can't do hikes".

**travel-plan** is a travel-planning skill for Claude and Codex. Hand it all of that: it checks real prices and routes, builds days you can actually manage, and gives you a web page. Pick the flights and hotels yourselves, watch the budget follow, see real roads on the map, and send the link to whoever is coming with you.

## Two real trips

| [![Oʻahu, five nights](docs/demo/og.png)](https://stevensun1005.github.io/travel-plan/demo/?lang=en) | [![Costa Rica, five nights](docs/costa-rica/og.png)](https://stevensun1005.github.io/travel-plan/costa-rica/?lang=en) |
| :--- | :--- |
| **Oʻahu · five nights in January**<br>Leave the Toronto snow behind: stand quietly at Pearl Harbor for a while, loop the island for turtles and stars, then chase one more sunset under sail. | **Costa Rica · Jan 6–11**<br>Out of the Toronto cold and south: one night to the sound of the Pacific, one day gliding over the cloud-forest canopy, three nights by the hot springs at the foot of a volcano. |

Both are real plans made with travel-plan for two people; click a card to open one, no sign-in needed. Prices are records and estimates from mid-November 2026: the Costa Rica flights, three hotels and rental car are booked and show what was paid; Oʻahu is **not booked yet**, and the booking page has the final price.

## Install in one message

Rather not type commands? Copy this whole block and send it to the Claude Code or Codex session you already use; it will install the skill for you:

```text
Please install the travel-plan skill: https://github.com/stevensun1005/travel-plan
- If you are Claude Code: run git clone https://github.com/stevensun1005/travel-plan ~/.claude/skills/travel-plan
- If you are Codex: git clone the repository into a temporary folder, then run python scripts/install.py inside it
- If it is already installed, git pull in the installed folder to update it
Then read its SKILL.md and tell me how to start my first trip plan.
```

For claude.ai or the Claude desktop app, see [Install](#install) below.

## What it does for you

### Prices: the same ticket, checked in several places

- It first asks whether you want nonstop flights and whether you prefer an airline, then checks the same flight or room on the airline site, Trip.com, Booking.com, Expedia and Vio, takes the cheapest and names where it came from.
- For Trip.com it tries the [official search service](https://github.com/Trip-com-Group/trip-deals-plugin) first (hotels, flights, trains, cars; no key). Trip.com has currently suspended searches, so until they return it checks the website instead.
- Flights are always compared with one carry-on bag per traveler; foreign currencies are converted at Bank of Canada rates.
- Every price carries the date it was checked; anything it cannot find is marked as an estimate, never made up. Car rentals are priced for the driver's real age, licence and rental period, including young-driver fees and insurance.

### Budget: chosen together

- Flights, hotels and cars are options; switch one and the total and remaining budget update at once, with a warning when you go over.
- Pick a flight+hotel package and the hotel and transfers switch to "included", so nothing is counted twice.
- Every slice of the spending chart opens into line items, like an expense app; categories chosen separately, such as two hotels or the car and its fuel, can share one slice.
- A "Cash to bring" section says how many US dollars and how much local currency to carry, where to get them and where only cash works.

### Map: real roads, not sketches

- Places use real coordinates and routes come from the OpenStreetMap road network, with day filters, leg distances and one-tap directions.
- Every place to see, eat or stay has a real address; tap "📍 address" in the itinerary to open Google Maps directions.
- A bundled offline base map keeps forests, lakes, rivers, country and province borders, roads, towns and villages, province and national-park names visible when a host blocks map tiles (as the Claude Artifact viewer on a computer does), with names appearing as you zoom in; zoom all the way out for a world map, and one button frames home and the destination together.
- Sightseeing buses, boats and park shuttles are never drawn as the shortest car route.

### Days and checklist: at your pace

- If you hand over an old plan, PDF or screenshots, every place in them is merged one by one, and the page gets a "check against the original plan" table explaining what was scheduled, swapped, kept as an option or dropped; a plan made from scratch has no such table.
- "She doesn't hike" keeps normal sightseeing and only swaps out trails; "no long drives at night" puts the long drives in daylight.
- The pre-departure checklist looks up visas and entry rules for each traveler's passport and residency, adds the bookings that sell out, and sorts everything by deadline with a countdown.
- The checklist and the budget are linked: switch the hotel, flight or activities in the budget and the bookings on the checklist follow; tick one off as booked and its budget card turns green.
- Every activity has "Love it / Maybe / Meh" buttons; anything you're unsure about (say, a hot spring she may skip) starts as Maybe, with priced alternatives listed underneath.
- Your choices are remembered: published as a Claude Artifact they follow your account to your phone and laptop; anywhere else, carry them over with the sync code or link from Sync at the very bottom of the page.

### Calendar: subscribe to the whole trip in one tap

- Tap "Subscribe in Calendar" at the top right of the daily itinerary and the whole trip goes into Apple Calendar (Google Calendar and Outlook can add it "from URL" too). It is its own calendar, rose pink by default, and one tap hides or shows all of it.
- Every timed item becomes an event that runs until the next one starts: leave at 9 a.m. and reach the next stop at 1 p.m., and the calendar shows 9:00–13:00. Flights across time zones use the real local times at both ends, as one event from take-off to landing.
- Titles start with an icon for the kind of plan: ✈️ flight, 🚗 drive, 🎟️ tour or ticket, 📸 sight, 🍽️ meal, 🏨 stay, ♨️ hot spring, 🛍️ shopping.
- Notes carry the address, a Google Maps directions link, opening hours, how long and how far the drive from the previous stop is, and the backup options, ready to tap on the road.
- When the plan changes the calendar updates itself: calendar apps fetch it again on their own schedule, and the file suggests every 12 hours.
- Subscribing needs the calendar file online: publishing to GitHub Pages includes it; with no site, `node scripts/export_calendar.mjs ./my-trip --gist` saves it as a secret GitHub Gist; inside a Claude Artifact the button opens a small hand-off page that passes it to your calendar. With nothing hosted the button downloads an `.ics` file instead, a one-time import that will not update; a "download the calendar file" link also stays at the very bottom of the page.

![Illustration of the subscribed calendar: a week of trip events, with the waterfall event showing its address, hours and drive time](docs/assets/calendar.en.png)

<sub>Drawn from the real calendar.ics exported from the Costa Rica plan, shown in Costa Rica time.</sub>

### Sharing: looks good when sent, and friends can make their own

- "Share route map" draws a hand-drawn poster of each day's route, place stickers and highlights, with a QR code in the corner and a little alpaca at the bottom. When several days of short trips crowd one small area, a zoomed-in inset sits in a corner; an empty corner gets a "From Toronto" map showing the home country, big countries, oceans, rivers and borders.
- A shared link shows a preview card with the route map in iMessage, WhatsApp, Telegram, Slack, Discord and claude.ai Artifacts.
- One button switches the whole page between Chinese and English, with no Chinese left in English mode; graph-paper and chalkboard themes; a layout made for phones.
- "Make your own" copies a prompt that a friend can paste into their own AI to make a page of their own.

![Graph-paper look: budget options, spending chart and expanded line items](docs/assets/budget.png)

| Offline base map | Share route poster |
| :---: | :---: |
| [![Land, forests, rivers, borders, road classes, route shields and place names](docs/assets/map.png)](docs/assets/map.png) | [![Hand-drawn poster with each day's route, place stickers, highlights and the alpaca](docs/assets/share-poster.png)](docs/assets/share-poster.png) |
| Road classes · route shields · rivers and borders · towns, national parks and bays | A colour per day · place stickers · zoomed inset · flight locator map · one-tap save |

**Multi-city trips can become a picker**: choose cities, reorder them and set nights per city, pick train or plane, and dates, lodging, routes and budget all follow; a match or show you must attend becomes the anchor. See the [multi-city workflow](references/multi-city.md).

## Install

The page needs no npm install and no API key. The local tools need **Python 3.10+**; Node.js 18+ is only for running tests during development.

### In Claude (updates itself)

Zip the [`claude-skill/travel-plan`](claude-skill/travel-plan/SKILL.md) folder (containing `travel-plan/SKILL.md`) and upload it in Claude's skills settings. It is tiny and does one thing: on every run it clones or `git pull`s this repository into `.skills/travel-plan` in the workspace, then follows the full `SKILL.md` there. Upload once and later updates apply on their own; if the pull fails it keeps using the copy it has and never touches your local files.

### In Codex

```bash
git clone https://github.com/stevensun1005/travel-plan.git
cd travel-plan
python scripts/install.py
```

It installs to `$CODEX_HOME/skills/travel-plan`, or `~/.codex/skills/travel-plan` when that is not set. If a folder with that name already exists, the installer keeps it and stops; use `--destination` for another location. Then invoke **`$travel-plan`** in Codex.

## Prompts to start with

**Plan from scratch**

```text
Use $travel-plan to plan a beach trip for two:
from my home city, five nights, with a cap on the total for flights, hotels and activities.
We want seafood, the ocean and snorkeling; maybe a convertible; no hiking.
Make hotels, flights and the car options, with the total and the chart updating as we choose.
Use what I have already told you and only ask about what is really missing.
```

**Merge old notes**

```text
Use $travel-plan to merge every place from the attached PDF into my current plan.
Keep the number of nights, drop what I said we will skip, and explain anything that does not fit, was swapped or depends on queues.
Recheck opening days, routes, reservations and the budget, and update the map.
```

**Get real quotes**

```text
Use $travel-plan to price flights for two adults on my dates and hotels for the whole stay.
Price the car for my actual age, licence and rental period, with taxes and insurance.
Give a few budget options with the check date, cancellation terms, bags, parking and anything not yet verified.
```

**Share it**

```text
Use $travel-plan to publish the finished plan as a page anyone with the link can open.
Keep the interactive budget and map, and give me a link you have confirmed works.
Do not upload the source files, publishing credentials or the whole working folder.
```

**Mix and match cities**

```text
Use $travel-plan to draft a few multi-country routes where I can pick cities, their order and nights in each.
Prefer trains but keep flights as an option, and plan around the match I have to attend.
Compare value with full Expedia fares for the matching dates, and flag quotes that need rechecking when conditions change.
Give every attraction a photo, why it is worth it, how long to stay and the ticket price.
When I change a choice, update dates, lodging, transport, map and budget together, and keep amounts I typed in.
```

## Try it without an AI

```bash
python scripts/create_trip.py ./my-trip --demo
python scripts/validate_trip.py ./my-trip
python scripts/serve.py ./my-trip
```

Open the address the last command prints. `--demo` is a fictional Vancouver sample with cached roads and an offline base map; leave it out for a blank plan.

```bash
# after editing trip-data.json, fetch real road geometry again
python scripts/fetch_routes.py ./my-trip

# offline base map (forests, lakes, rivers, borders, roads, towns and villages, province and park names);
# with shapely installed mainland coastlines get filled, --detail full adds tertiary roads and smaller places
python scripts/fetch_basemap.py ./my-trip

# link preview card; add --url when publishing to a fixed address
python scripts/make_card.py ./my-trip --url https://your-site/

# calendar.ics / calendar.en.ics; host them on GitHub Pages to subscribe,
# or with no site add --gist to save a secret GitHub Gist (needs a signed-in gh)
node scripts/export_calendar.mjs ./my-trip --gist

# package only the files the page needs; the output folder must be new or empty
python scripts/package_site.py ./my-trip ./site-output
```

The whole plan lives in one `trip-data.json`. See [data.md](references/data.md) for fields, [research.md](references/research.md) for pricing and scheduling rules, and [sharing.md](references/sharing.md) for publishing.

## Why the budget never quietly doubles

- A round-trip fare is one total, never counted once per direction.
- Hotels cover the whole stay; meals, parking and mandatory fees say whether they are included.
- Dinners, tickets and transfers already in a package count once; a flight+hotel package locks the included hotel to "included".
- Amounts that depend on the flight, such as bag fees, change with it.
- Everything adds up in the smallest currency unit; negative numbers, blanks and broken saved data cannot throw the total off.
- The chart only shows money being spent, never the unspent budget; each category's line items must add up to its amount, and the validator checks.
- "Cash to bring" is advice about cash, not another expense, and stays out of the chart.

## FAQ

<details>
<summary>Does the "live budget" fetch new flight and hotel prices?</summary>

No. "Live" means it recalculates the moment you change an option or an amount. Prices are dated quotes or estimates; to update them, ask the AI to check again.

</details>

<details>
<summary>Can it import a PDF?</summary>

PDFs with text are converted first, page images are checked when needed, and every place is scheduled one by one. Scanned PDFs may need OCR; anything it cannot read is reported, never presented as read.

</details>

<details>
<summary>Is the map real or just a sketch?</summary>

It uses Leaflet, OpenStreetMap and real coordinates, with road lines from cached OSRM results. Without road data it shows places and directions and draws no invented curves.

Under the online map sits an offline base map built from OpenStreetMap data, so hosts that block outside images (such as the Claude Artifact viewer on a computer) still show forests, lakes, rivers, borders, roads, towns and national parks, with names appearing as you zoom in; under that is a bundled simplified world map (Natural Earth, public domain), so zooming out to a whole continent never goes blank. Borders are approximate.

</details>

<details>
<summary>Do two people's choices sync?</summary>

It depends on where the page lives. Published as a Claude Artifact, choices are saved in the cloud: you and anyone with edit access see the same set on computer and phone, and read-only viewers can look but not change them. On other hosts choices stay in each browser; tap "Sync" at the very bottom of the page and send the sync code or link to share the same set. A local address (`127.0.0.1`) only opens on your own computer; to share, publish to a host others can reach.

</details>

<details>
<summary>Will it book, pay or send messages for me?</summary>

No. Making a plan is not permission to buy or send anything; everything stays "not booked", and publishing and payment are always yours to confirm.

</details>

<details>
<summary>Do small edits rerun everything?</summary>

No. An existing plan only changes the part you asked about; earlier decisions, checklists and other data are kept.

</details>

## Development

```bash
python -m unittest discover -s tests -p "test_*.py"
node --test
node --check assets/starter/app.mjs
node --check assets/starter/calendar.mjs
node --check assets/starter/share-map.mjs
```

Tests cover budget combinations, bag fees, package locking and release, money precision, zero spending, broken saved data, untouched choices following a new default, flight switching, calendar export (time zones, cross-zone flights, drive and opening-hour notes, line folding, zip packing, the subscribe relay link), data and poster references, offline base map generation (offline, with sample data), preview-card tags, and packages that leave out source PDFs, `.env` files and publishing credentials.

Specific issues, reproducible itinerary edge cases and small complete PRs are welcome. Please add tests that show the behavior of new features, and use fictional data in public samples.

## License

[Apache-2.0](LICENSE) with an attribution [NOTICE](NOTICE). You may use, modify and redistribute it, commercially too; **any copy, fork, port or rewrite (including versions regenerated with an AI assistant) must keep `LICENSE`, `NOTICE` and the header comment in each source file, and credit:**

> Based on travel-plan by Steven Sun — https://github.com/stevensun1005/travel-plan

Making your own trip page with the skill needs nothing extra: generated pages carry the header, a footer GitHub link, the poster QR code and the alpaca.

Versions published before 2026-11-16 were MIT licensed, and copies of those versions stay under MIT (which also requires keeping the copyright notice). Map data and bundled components keep their own licenses; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
