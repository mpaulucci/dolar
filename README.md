# Dólar hoy

A tiny installable web app (PWA) showing Argentina's MEP and crypto dollar rates, plus oficial, blue, CCL and tarjeta.
Rates come live from https://dolarapi.com (free, no API key) every time the app opens, and every 5 minutes while it is open.

## Files
- `index.html`: the whole app (HTML + CSS + JS)
- `manifest.json`: name, icons, standalone display (this is what makes it installable)
- `sw.js`: service worker; caches the app shell so it opens instantly and works offline (shows the last rates)
- `icon*.png`, `icon.svg`: app icons

## Deploy on GitHub Pages
1. Create a new repo on GitHub (e.g. `dolar-hoy`). It can be public, or private if you have a paid plan.
2. Upload all these files to the root of the `main` branch ("Add file → Upload files").
3. Settings → Pages → Source: "Deploy from a branch" → `main` / `/ (root)` → Save.
4. After about a minute it is live at `https://<your-user>.github.io/dolar-hoy/`.

## Install on the Pixel
Open that URL in Chrome → ⋮ menu → **Install app** (or "Add to home screen" → Install).
It opens full-screen with its own icon, without the browser bar.

## Updating it later
Edit `index.html`, then bump `VERSION` in `sw.js` (e.g. `v1` → `v2`) so phones fetch the new version.
