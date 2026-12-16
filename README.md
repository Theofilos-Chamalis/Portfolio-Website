# Portfolio-Website

Personal portfolio of Theofilos Chamalis. Static HTML and CSS with no framework, plus a small PHP contact form.

Live:
- https://www.cs.uoi.gr/~thchama/ (canonical)
- https://portfolio.evoptt.com/

## Edit

`index.html` and `evo-ptt.html` are generated, so edit the files in `src/` and rebuild. You need only Python 3:

```sh
python3 src/build.py
```

| File | What it holds |
| --- | --- |
| `src/content.json` | Jobs, projects, open source and skills |
| `src/templates/` | Page text and metadata |
| `src/styles/site.css` | Styles, inlined into both pages |
| `src/scripts/` | Section links and the contact form, inlined into the home page |
| `src/structured_data.py` | Schema.org data for search engines |
| `src/partials.py` | HTML for jobs, projects, repositories and the footer |
| `src/world_map.py` | The map at the top. Its cities are the `place` of each job in `content.json` |
| `src/land-dots.json` | The dotted land, made once by `src/make_land_dots.js` |
| `src/cv/cv.typ` | The CV |

Build the CV with [Typst](https://typst.app) and the Arial font: `typst compile src/cv/cv.typ Theofilos_Chamalis_CV-2026.pdf`

The favicon is `images/favicon.svg`. If it changes, export `favicon.ico` (16, 32 and 48 px) and `images/apple-touch-icon.png` (180 px, square corners) from it.

After a content change, update the dates in `sitemap.xml` and `UPDATED` in `src/structured_data.py`.

## Deploy

Upload everything except `src/` to `public_html` on the university account over SFTP. Upload `index.html` last. The Apache settings for that server are in `src/server/.htaccess`; they go in `public_html` too. Cloudflare reads `_headers` instead.

The contact form on both addresses posts to `php/contact.php` on the university server. Keep `googledc917b310fdfdd4c.html`: Google Search Console needs it.

## Author

[Theofilos Chamalis](https://github.com/Theofilos-Chamalis)

## Version

2.0
