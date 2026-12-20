---
version: 1
slug: "scripts-build-site-mjs"
primary_target: "scripts/build-site.mjs"
related_targets: ["site-assets/site.css"]
---

# Homepage (corevideo.io /) — CoreVideo system

Scope: replace homeContent() in scripts/build-site.mjs plus home CSS in site-assets/site.css. Mode: Persuade. Audience and facts: PRODUCT.md. Primary action: Download CoreVideo Pro (v1.5.0 Setup.exe). Owner picks 2026-12-19: multiview layout; headline "Every seat in the control room. One system."; first copy draft rejected as weak, so every tile names a concrete job.

Constraints: existing site world (site-shell.css tokens, Space Grotesk + IBM Plex Mono, multiview mark); status chips on every tool (Available / Beta / Coming / Free / Source install); no invented metrics, testimonials, prices.

## Direction contract

THESIS: The homepage is a Pro multiview. Pro is the Program tile carrying the offer and the download; every other tool sits in a monitor tile with its crew position and tally. Refuses the product-card grid.

OWN-WORLD: Navy console ground, panel tiles with hairline bezels, a mono top bar per tile (position, source label, status), red PGM border on Pro, amber PVW border on the next tile, mint accent for live and actions.

STORY: The visitor sees that CoreVideo covers every crew seat, reads that Pro is the hub, scans which seat they fill, and downloads Pro. Below: why Pro holds the show together (four pillars), one account (coming), start points.

FIRST VIEWPORT: 4x3 multiview filling the content width under the header; Program tile spans 2x2 top-left with headline, lede and Download CoreVideo Pro button; seven tiles around it; ends inside 900px at desktop.

FORM: multiview wall, position 3 of my grounded list; seed: 2a64b742a2f97549

FINISH: "unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance"
