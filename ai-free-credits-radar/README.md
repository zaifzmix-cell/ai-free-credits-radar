# AI Free-Credits Radar (Open build track)

Static site tracking official free credits, trials and promotions for
ChatGPT, Codex and Claude, for indie hackers and solo builders.

- `index.html` — single-page site, provider filter, expired + debunked sections
- `data.json` — verified offers dataset (checked 2026-12-12 against official
  provider pages; community posts treated as leads only, never evidence)

## Run / deploy
Any static host works (GitHub Pages, Netlify, Vercel, Cloudflare Pages):
```bash
python3 -m http.server 8000   # local preview, then open http://localhost:8000
```
Deploying publicly and creating the GitHub repo need the user's go-ahead.
Once public, point the Fetch.ai agent's `RADAR_DATA_URL` at the hosted
`data.json` for live lookup, and use the public URL as the project's
live link in the Merry Shipmas submission.

## Updating data
Re-verify each offer on its official source page before changing amounts,
eligibility or deadlines; update `verified_on` in data.json each pass.
