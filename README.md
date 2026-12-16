# Portfolio-Website

Personal portfolio of Theofilos Chamalis. Static HTML and CSS with no framework, plus a small PHP contact form.

Live:
- https://www.cs.uoi.gr/~thchama/ (canonical)
- https://portfolio.evoptt.com/

## Edit

`index.html` and `evo-ptt.html` are generated, so edit the files in `src/` and rebuild:

```sh
python3 src/build.py
```

- `src/build.py`: jobs, projects, open source, skills and structured data
- `src/index.html`, `src/evo-ptt.html`: page text and metadata
- `src/site.css`: styles, inlined into both pages
- `src/cv/cv.typ`: the CV. Build it with [Typst](https://typst.app) and the Source Sans 3 font: `typst compile src/cv/cv.typ Theofilos_Chamalis_CV-2026.pdf`

After a content change, update the dates in `sitemap.xml`.

## Deploy

Upload everything except `src/` to `public_html` on the university account over SFTP. Upload `index.html` last.

The contact form on both addresses posts to `php/contact.php` on the university server. Keep `googledc917b310fdfdd4c.html`: Google Search Console needs it.

## Author

[Theofilos Chamalis](https://github.com/Theofilos-Chamalis)

## Version

2.0
