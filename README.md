# Dólar hoy

A tiny installable web app (PWA) showing how many pesos you get per dollar: Belo (USDC) as the main card, plus MEP, cripto, oficial, blue and CCL.
All prices are the *compra* rate (what you receive when selling dollars); the Belo card shows how it compares with the oficial (highlighted) and MEP rates.
Each row in the list shows its change vs yesterday's close and vs 30 days ago (daily history from https://api.argentinadatos.com, fetched once a day).
A "Tipo de cambio real" card shows:
- **ITCRM** (BCRA's multilateral real exchange rate, base 17-12-15 = 100; lower = stronger peso) with 1d and 12m change and where today sits vs. all days since 2003. A GitHub Action (`.github/workflows/itcrm.yml`) downloads BCRA's Excel twice a day and writes `itcrm.json`, because the BCRA file can't be fetched from a browser. The 30d change is not shown: BCRA's most recent values are provisional and, as of Dec 2026, the 30d move was hard to reconcile with the nominal move plus published/expected inflation.
- **Peso real vs USD** (up = stronger peso) over the last 30 days and 12 months, to today: the cripto dollar (closest proxy for Belo) against a daily CPI index built from INDEC monthly IPC (spread geometrically within each month) and, after the last published month, extended at the average of the last 3 months.
A converter (input in thousands of pesos: type 55 for $55.000, and 9.1 or 9,1 for $9.100) turns a peso price into the USDC it costs you when selling in Belo, and that cost in euros at the ECB EUR/USD reference rate (Frankfurter API).
Offline, the app keeps showing the last saved values with a small "Sin conexión" badge.
Rates come live every time the app opens, and every 5 minutes while it is open, from https://dolarapi.com and, for Belo, CriptoYa's USDC/ARS quote (https://criptoya.com/api/belo/usdc/ars/1). Both are free and need no API key.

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
Edit and push. Bump `VERSION` in `sw.js` too; the installed app checks for a new version every time it is opened and reloads itself (GitHub Pages' CDN can add a few minutes of delay).
