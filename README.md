# Top 2000 genre map

An interactive genre map of the NPO Radio 2 Top 2000 (2026 edition), inspired by the genre map of School of Rock (sorock.nl).

Views:
- **Stamboom**: 65 genres in 13 families on a timeline, with lines showing which genre grew out of which. Bubble size is the number of songs in the list.
- **Wereld**: the same genres at the place where they emerged.
- **Hitlijst**: all 2000 songs as dots, ranked 1 to 2000, coloured by genre family.
- **Jaren**: the same dots stacked by release year.

Click a genre to read about it and see its songs. Filter by rank (top 10 to all 2000), toggle families, search songs/artists/genres, and play back the history of pop music.

## Build

```
python -I tools/build.py
```

This merges `data/raw.json` (parsed from the NPO PDF with `tools/parse.py`, needs `pymupdf`), `data/genres.json`, `data/desc.json` and `data/classified/part*.json` into the single file `index.html` (template: `src/index.html`). Open `index.html` directly or serve the folder (`serve.cmd`).

## Data caveats

Genre, release year and country of each song were assigned from general music knowledge, not from a database. Release years of some Dutch-language songs are estimates. Corrections are welcome in `data/classified/`.

## Live

https://top2000genres.gsleraar.workers.dev (Cloudflare Worker, static assets). Deploy: `python -I tools/build.py` then `wrangler deploy`.
