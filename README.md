# Bonebed Trivia

A dinosaur guessing game for phones. Each round you get clues about one prehistoric creature and type a guess after each clue. Name it in as few clues as possible: lowest total score wins.

## How it is built

- Plain HTML, CSS and JavaScript. No build step, no server, no accounts, no tracking.
- Hosted free on GitHub Pages.
- Game content (creatures and clues) lives in a Google Sheet, published to the web as CSV. The game reads it live; `data/content.json` is a backup copy used if the sheet can't be reached.
- Drawings are SVG files in `images/`, named in the sheet's "Drawing file" column.

## Files

| Path | What it is |
|---|---|
| `index.html`, `css/style.css` | The page and its look |
| `js/config.js` | Settings: sheet links, rounds per game, scoring, checked-clues-only switch |
| `js/content.js` | Loads the sheet (or the backup) |
| `js/match.js` | Spelling-tolerant guess checking |
| `js/game.js` | Level pools, picking creatures, scoring |
| `js/storage.js` | Recent creatures and best scores, saved on the device |
| `js/app.js` | Screens and game flow |
| `scripts/update-backup.mjs` | Refreshes the backup copy from the sheet (`npm run backup`) |
| `tests/` | Automated tests (`npm test`) |

## Run locally

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.
