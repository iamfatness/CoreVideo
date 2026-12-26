# CoreVideo Site Design System

The public site (`corevideo.io`) uses the same **broadcast-console design
language** as the CoreVideo Pro desktop app, so the two read as one product.
The app's canonical tokens live in
`native-shell/CoreVideoPro.WinUI/Themes/StudioTheme.xaml` (in the CoreVideoPro
repo); the site mirrors them.

## Where it lives

- **`site-assets/site-shell.css`** — tokens (`:root`), fonts, header, footer and
  navigation. Copied to `public/assets/site-shell.css`.
- **`site-assets/site.css`** — page components and layouts (homepage multiview,
  product pages, docs). Copied to `public/assets/site.css`.
- **`site-assets/fonts/*.woff2`** — self-hosted, Latin-subset app fonts, copied to
  `public/assets/fonts/`. Served under CSP `font-src 'self'`.
- Brand mark + favicon are generated in `build-site.mjs` (`MULTIVIEW_MARK`,
  `favicon.svg`).
- `PRODUCT.md` (repo root) holds product truth for site copy: audience,
  positioning, the status of every CoreVideo tool, and what must not be claimed.

## Tokens (`site-shell.css`)

| Token | Value | Role |
|---|---|---|
| `--bg` | `#111620` | Page background (navy console) |
| `--panel` | `#171e2a` | Panels, monitor tiles |
| `--surface` | `#202a38` | Hover / raised surface |
| `--field` | `#10151f` | Screen inset (multiview wall ground) |
| `--line` | `#354050` | Hairline borders, tile bezels |
| `--tx` | `#f0f3f6` | Primary text |
| `--mut` | `#aebaca` | Secondary text |
| `--dim` | `#94a3b6` | Tertiary labels |
| `--accent` | `#9ce6bb` on `--accent-ink` `#12271d` | Brand, live, primary actions, Available |
| `--program` | `#f4ba66` | Preview tally (PVW), Beta, yellow tally |
| `--air` | `#f2766d` | Program tally (PGM), on air |

Radius 9px default (6px small, 15px large). No drop shadows: elevation is tonal
(surface steps + hairline borders), matching the app.

## Type

- **Space Grotesk** (variable, wght 300–700) — UI and display. Kept on purpose:
  it is the Pro app's face.
- **IBM Plex Mono** (400/500/600) — telemetry only: monitor bars, crew-seat
  labels, status chips, timecodes. Uppercase with wide tracking.

## Signature idioms

- **Multiview brand mark** — 2×2 monitor grid with the top-right tile live-green
  (mirrors `Controls/MultiviewMark.xaml`). Header logo + favicon.
- **Homepage multiview** (`.mv-wall`) — the homepage is a Pro multiview. Pro is
  the Program tile (`.mv-pgm`, `--air` border) carrying the headline and the
  download; the next tool is Preview (`.mv-pvw`, `--program` border); every other
  tool is a monitor tile with a mono bar (crew seat + status chip) over its name,
  the job it does in one line, and a sentence of specifics.
- **Status chips** (`.mv-status-*`) — Available / Free (accent), Beta (program),
  Coming (dashed, muted), Source install (neutral). Every tool shows its true
  status; see `PRODUCT.md`.
- **Tally states** (`.tally-states`) — full-colour phone screens using the tally
  tokens: `--air` on air, `--program` get ready, `--accent` off air.
- **Product page hero** — copy beside a real screenshot in a framed
  `.product-shot`, or an authored figure when no screenshot exists yet.

## Changing the design

Edit `site-assets/site-shell.css` or `site-assets/site.css`, run `node scripts/build-site.mjs` to check
it locally, and commit the source (`public/` is generated and git-ignored). To refresh fonts, re-subset from the app's
`Assets/Fonts/*.ttf` with `python -m fontTools.subset ... --flavor=woff2`.
