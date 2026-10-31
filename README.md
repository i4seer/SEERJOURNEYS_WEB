# JOURNEY Website

Static production-ready website inspired structurally by the supplied Seer Worlds site, rebuilt with a distinct **Journey** identity.

**Series name:** Journey  
**Written by:** B. Carter  
**Published by:** Seer Press  
**Status:** Ten-book series — Books 1–4 published in Kindle and paperback; Books 5–10 forthcoming.

## Pages
- `/` — full-width road landscape hero and series home
- `/books` — published-book library and development notice
- `/books/<slug>` — individual book pages
- `/journey` — spoiler-marked book-by-book journey with one progressive map per book and a complete final series map
- `/about`
- `/news`
- `/contact`

## Map note
The reader maps are schematic and intentionally labeled not to scale. They are derived from manuscript geography and plot relationships, not invented as precise surveyed cartography.

## Hosting
The files are root-relative and ready for static hosting. `CNAME` contains `journey.i4seer.com`; the current domain and hosting configuration are preserved.

## October 22, 2026 refresh

- Updated all ten covers from the latest print-ready front panels and versioned every reference.
- Verified all six individual edition URLs for the three published books. See publication-sources.json.
- Added the supplied signed author note and refreshed publication news.
- Brought book detail pages into the Seer Worlds layout rhythm with a 330px cover column, purchase links, and current cover-copy.txt sections. Existing descriptions, progression, navigation, and Known Network panels remain.
- Added a professional landscape hero using the built-in image-generation tool, with book covers 1 and 3 as visual references. The source image is assets/hero-road.png; the optimized website asset is assets/hero-road.webp. See assets/hero-road-prompt.txt for the full prompt.
- Preserved all map assets and map-specific styling.

## October 26, 2026 artwork refresh

All ten current source covers and book illustrations are exported by `scripts/sync_journey_artwork.py --source C:/SEERJOURNEYS` (Pillow, fonttools, beautifulsoup4). The warm contour-map paper, compass wordmark, pine ink, amber rules and licensed Alfa Slab One lettering match the approved Concept 4 cover design. The first three published books appear on the home and Books shelves, followed by a development notice. Existing reader maps and edition links are retained. Source books are never rebuilt by this script. Provenance is in `data/journey-artwork.json`.

## October 31, 2026 publication update

The Road Through Blackwood (Book 4) is published in Kindle and paperback. Its verified edition links are in `publication-sources.json`: Kindle B0HPY1Y6KK, paperback B0HPYBK1L9 (ISBN 9798950268335). The author-supplied B0H8WDL283 link was checked and belongs to Seer Frights Book 2; it is not used for Journey. The current Book 4 cover was exported from SEERJOURNEYS without changing other book artwork.

The homepage and Books page now show four published books and one development notice. Book 4 has purchase buttons and an October 31 News announcement. `publication-sources.json` drives these shelves, status labels, edition links and announcements through `scripts/journey_publication.py`, so an artwork refresh preserves publication updates. Use `python scripts/sync_journey_artwork.py --pages-only` to render publication changes, or `--book 4` to refresh just Book 4 artwork as well. Existing maps, stories, domain and hosting settings are retained. No deployment is performed by these commands.

## Domain links prepared October 31, 2026

This local project targets `https://journey.i4seer.com/`. Website links, metadata and page generators use the i4seer.com collection subdomains. The publisher bar links to i4Seer Home and all six collections, with a compact Collections menu on smaller screens. Family links open in the same tab; Amazon links remain unchanged. Local CNAME files are prepared for the target addresses. Deployment, GitHub Pages settings, DNS, redirects and validation are handled by the site owner. No deployment or validation is performed by this update. Historical verification records in docs retain their original addresses and dates.
