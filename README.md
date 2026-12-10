# RobuxCalc — Robux ⇄ USD, DevEx & 30% Tax Calculator

A fast, dependency-free static site with three Roblox calculators on one page:

1. **Robux ⇄ money converter** — creator cash-out value (DevEx) vs. the price players pay, in USD, KRW, EUR, JPY and GBP, in both directions.
2. **30% marketplace tax calculator** — sale price → creator payout, and the reverse (target payout → the price to list at).
3. **DevEx payout & eligibility estimator** — the 30,000 Earned Robux minimum, the estimated payout, and the Robux needed to reach a cash-out target.

Live: <https://happytime1991.github.io/robux-devex-calculator/>

## Official numbers used (verified 10 December 2026)

| Fact | Value | Source |
| --- | --- | --- |
| DevEx standard rate | **$0.0038 per Earned Robux** (30,000 R$ = $114), since 5 Sep 2025 | [Roblox DevEx docs](https://create.roblox.com/docs/production/monetization/developer-exchange) |
| DevEx rate for older balances | $0.0035 per Earned Robux (30,000 R$ = $105), Robux earned before 5 Sep 2025 | [DevEx help page](https://en.help.roblox.com/hc/en-us/articles/13061189551124-Developer-Exchange-Help-and-Information-Page) |
| US 18+ exchange rate | **$0.0054 per Robux** (30,000 R$ = $162), since 8 Jun 2026, eligible US 18+ in-experience spend only | [18+ rate](https://create.roblox.com/docs/production/monetization/18-plus-devex-rate) |
| Payout minimum | 30,000 Earned Robux, every cash-out | DevEx docs |
| Eligibility | 13+, verified email, DevEx portal account, W-9/W-8 on file, ToU compliance | DevEx docs |
| Marketplace fee (in-experience) | **30% to Roblox, 70% to the creator** | [Fees & commissions](https://create.roblox.com/docs/marketplace/marketplace-fees-and-commissions) — "You receive 70% of Robux spent" |
| UGC avatar items | 30% creator / 40% seller / 30% Roblox; progressive creator share up to 70% in the Marketplace | Fees & commissions |
| US web pack prices | 270 R$ $2.99 · 500 $4.99 · 1,000 $9.99 · 1,500 $14.99 · 2,000 $19.99 · 3,625 $34.99 · 5,250 $49.99 · 11,000 $99.99 · 24,000 $199.99 | [Buy Robux](https://www.roblox.com/upgrades/robux) |
| FX reference rates | ECB via Frankfurter API, 9 Dec 2026 (USD→KRW 1,319.41, EUR 0.91912, JPY 161.19, GBP 0.76645) | <https://api.frankfurter.dev/v1/latest?base=USD> |

Buying in the app stores (iOS/Android) or on Xbox gives fewer Robux for the same price (e.g. 400 R$ for $4.99 instead of 500 R$), so the site always uses the web list prices.

## Structure

```
index.html          everything: markup, CSS and JS inlined (single request, no build step)
robots.txt          open to search and AI crawlers, points to the sitemap
sitemap.xml         one URL
assets/og-image.png 1200×630 Open Graph card
assets/make_og.py   script that generated the OG card
.nojekyll           serve files as-is on GitHub Pages
```

## Maintaining it

- **Rates change** → edit the constants at the top of the `<script>` block in `index.html`
  (`DEVEX`, `DEVEX_US18`, `MIN_EARNED`, `FEE`, `PACKS`) and the same numbers in the static tables,
  the JSON-LD, and this README. Update the "verified" dates in the hero, tables and footer.
- **Currency** → `FX_FALLBACK` holds the baked-in rates. The page also fetches live ECB rates on load and
  silently falls back to the baked-in values if that request fails.
- **AdSense** → three `<!-- AdSense Slot: … -->` placeholders mark the recommended positions
  (under the hero, between the calculators and the tables, and before the FAQ). Add the AdSense script
  tag in `<head>` and paste each responsive ad unit inside the matching `.ad-slot` div.
- **Deploy** → the site is served from the `main` branch root by GitHub Pages; push and it rebuilds.

## Notes

- No cookies and no storage of inputs: every calculation runs in the browser. Page views are counted in
  aggregate with GoatCounter (cookie-free, no personal data, honours Do Not Track).
- Not affiliated with, endorsed by, or sponsored by Roblox Corporation. Roblox, Robux and DevEx are trademarks of Roblox Corporation.

## Visitor stats

Page views are counted by [GoatCounter](https://www.goatcounter.com/): cookie-free, aggregate only,
no personal data, and visitors whose browser sends Do Not Track are not counted at all.
The script lives just before `</body>` on every page except `embed.html`, which is shown inside other
sites and would otherwise count their traffic.

- Dashboard: <https://happytime1991.goatcounter.com/>
- Exclude your own views in one browser: open any page with `#toggle-goatcounter` at the end of the URL.
