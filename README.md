# Srinivasateja Songa — personal research site

Static academic site for Srinivasateja (Srini) Songa. Pages are plain HTML and CSS. Publications are rendered from a single data file so a new paper or award is a one-record change.

## Local preview

```bash
python3 scripts/build.py
python3 -m http.server 8000 --directory public
```

Then open [http://127.0.0.1:8000](http://127.0.0.1:8000).

`npm run build` runs the same Python renderer and writes the deployable site to `public/`. The committed `index.html` is the built page, so a static host can also serve the repository root without a Node toolchain.

## Add or update a publication

1. Edit [`data/publications.json`](data/publications.json).
2. Copy an existing object and change the fields.
3. Rebuild: `python3 scripts/build.py`.

Useful fields:

| Field | Purpose |
| --- | --- |
| `title` | Full paper title |
| `authors` | Author list, in published order |
| `venue` | Conference, journal, or preprint note |
| `year` | Year |
| `doi` | DOI string, if one exists |
| `url` | DOI, arXiv, or other public paper page |
| `urlLabel` | Link label, such as `DOI` or `arXiv` |
| `note` | Optional status, such as `DOI pending` |
| `badges` | `best-paper` and/or `first-author` |

Keep the list in the order you want it to appear. After editing, rebuild and commit `data/publications.json`, `index.html`, and the refreshed `public/` folder.

## Swap the headshot

The hero photo is a single path: [`assets/headshot.jpg`](assets/headshot.jpg). A WebP companion lives at `assets/headshot.webp`.

To replace the photo:

1. Crop a square portrait centered on the face, about 600×600 pixels.
2. Save it as `assets/headshot.jpg`.
3. Optionally export the same crop as `assets/headshot.webp`.
4. If the social card should match, rebuild `og.jpg` from the new portrait.

The Open Graph image is [`og.jpg`](og.jpg) at the site root.

## Point a custom domain

1. Publish or host the site on any static host.
2. At your DNS provider, add the records the host asks for. Typical setups:
   - an `A` / `AAAA` record for the apex domain, or
   - a `CNAME` from `www` to the host’s hostname.
3. In the host’s dashboard, attach the custom domain and wait for TLS to issue.
4. After the domain is live, you can add a canonical URL in `src/index.template.html` and rebuild.

No application server or database is required.
