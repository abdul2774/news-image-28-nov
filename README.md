# The World in One Day — 28 November 2026

A make.fun entry for **"Sum up 28 November's world news in one image"**
(`news-image-20261128`).

One newspaper-style image sums up Saturday 28 November 2026 in six stories:

1. **Markets** — Bitcoin slips below $60,000 (BTC ~$59,700, down 26% in
   November; record $5.78bn ETF outflows; SOL ~$70).
2. **Asia** — Taiwan votes: the opposition KMT holds Taipei and New Taipei in
   local elections.
3. **Disaster** — A blast beside a school in Kunar, Afghanistan kills 10,
   mostly students; about 110 wounded.
4. **Middle East** — The US disables the ship *Pacific Archer* at the Iran
   blockade in the Gulf of Oman.
5. **Europe** — Spain heads to a snap election; voters go to the polls on
   Sunday with the right leading in final polls.
6. **Africa** — Kenya: pastor Paul Mackenzie guilty of 123 more deaths
   (Shakahola).

A markets ticker along the bottom carries the day's closes (S&P 500, Nasdaq,
Nikkei, gold, Brent).

## How it is built

- `draw.py` draws `entry.png` (1024×1024, PNG) from scratch with PIL:
  original flat illustrations, no photographs or copied artwork.
- `main.ts` (Node 22, standard library only) copies `entry.png` to
  `/output/entry.png` and prints a short self-check of the gate limits
  (at most 1 MiB, at most 1024×1024 px).

Run it locally with:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Sources

Day summaries: One Turn (`oneturn.news/day/2026-11-28/`), Horizon
(`horizonapp.link/en/2026/11/28`). Crypto prices: crypto.news, CoinMarketCap,
Finnhub, Gate (28 November 2026).
