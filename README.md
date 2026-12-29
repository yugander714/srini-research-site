# Srinivasateja Songa — personal research site

Static academic site for Srinivasateja (Srini) Songa. Pages are plain HTML and CSS. Publications are rendered from a single data file so a new paper or award is a one-record change.

The site is meant to be served by GitHub Pages from the `main` branch root at [https://yugander714.github.io/srini-research-site/](https://yugander714.github.io/srini-research-site/). Asset links are relative, so they keep working under that `/srini-research-site/` subpath.

## Local preview

```bash
python3 scripts/build.py
python3 -m http.server 8000
```

Then open [http://127.0.0.1:8000](http://127.0.0.1:8000).

To check the GitHub Pages subpath locally, serve the parent folder and open `/srini-research-site/`:

```bash
python3 scripts/build.py
mkdir -p /tmp/pages-parent
ln -sfn "$PWD" /tmp/pages-parent/srini-research-site
python3 -m http.server 8000 --directory /tmp/pages-parent
```

Then open [http://127.0.0.1:8000/srini-research-site/](http://127.0.0.1:8000/srini-research-site/).

`npm run build` runs the same Python renderer. The committed `index.html` is the built page, so GitHub Pages can serve the repository root without a Node toolchain.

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

Keep the list in the order you want it to appear. After editing, rebuild and commit `data/publications.json`, `index.html`, `robots.txt`, `sitemap.xml`, and the refreshed `public/` folder.

## Swap the headshot

The hero photo is a single path: [`assets/headshot.jpg`](assets/headshot.jpg). A WebP companion lives at `assets/headshot.webp`.

To replace the photo:

1. Crop a square portrait centered on the face, about 600×600 pixels.
2. Save it as `assets/headshot.jpg`.
3. Optionally export the same crop as `assets/headshot.webp`.
4. If the social card should match, rebuild `og.jpg` from the new portrait.
5. Rebuild so `public/` picks up the new files.

The Open Graph image is [`og.jpg`](og.jpg) at the site root.

## Change the site URL or add a custom domain

The public base URL lives in one place: [`data/site.json`](data/site.json).

```json
{
  "baseUrl": "https://yugander714.github.io/srini-research-site/",
  "googleSiteVerification": "hME9yb4GXf2Owsqz_SppaDqotRmW0NmhTmCffW9hnTs"
}
```

Canonical tags, Open Graph and Twitter image URLs, JSON-LD, `robots.txt`, and `sitemap.xml` are all generated from `baseUrl`. Keep the trailing slash.

To switch to a custom domain later:

1. Point the domain at GitHub Pages with the DNS records GitHub asks for.
2. Add a `CNAME` file at the repository root containing only the custom hostname, for example `www.example.com`.
3. Set `baseUrl` in `data/site.json` to `https://www.example.com/`.
4. Rebuild and commit the generated files.
5. In the repository Settings → Pages screen, set the custom domain and wait for HTTPS.

Relative asset paths do not need to change when the domain changes.

## Google Search Console

`googleSiteVerification` holds the Google Search Console token. The build writes it into the `google-site-verification` meta tag in the page head. To replace the token, update `data/site.json`, rebuild, and commit.

No application server or database is required.
