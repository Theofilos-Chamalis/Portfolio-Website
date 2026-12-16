"""HTML for the repeated parts of the pages. Text comes from content.json and is escaped here."""
import re
from html import escape

GITHUB = "https://github.com/Theofilos-Chamalis/"
PROJECT_IMAGE_SIZES = "(max-width:460px) 92vw,(max-width:1000px) 45vw,(max-width:1440px) 282px,16vw"


def text(value):
    return escape(value, quote=False)


def link(name, url):
    return f'<a href="{escape(url)}">{text(name)}</a>' if url else text(name)


def slug(value):
    return re.sub(r"\W+", "-", value.lower()).strip("-")


def job(item):
    stack = f'<p class="stack">Built with {text(item["stack"])}</p>' if "stack" in item else ""
    figure = ""
    if "figure" in item:
        figure = (
            f'<div class="figure"><div class="big">{text(item["figure"])}</div>'
            f'<span>{text(item["figure_label"])}</span></div>'
        )
    return (
        f'<li id="{slug(item["company"])}"><div><h3>{link(item["company"], item.get("url"))}</h3>'
        f'<p class="role">{text(item["role"])}</p><span class="when">{text(item["period"])}</span></div>'
        f'<div><p>{text(item["summary"])}</p>{stack}</div>{figure}</li>'
    )


def project(item):
    image = f'img/{item["image"]}'
    return (
        f'<li><img src="{image}-400.webp" srcset="{image}-400.webp 400w,{image}-760.webp 760w" '
        f'sizes="{PROJECT_IMAGE_SIZES}" width="760" height="428" loading="lazy" '
        f'alt="Screenshot of {escape(item["name"])}">'
        f'<h3>{link(item["name"], item.get("url"))}</h3><p>{text(item["summary"])}</p></li>'
    )


def repository(item):
    return f'<li>{link(item["name"], GITHUB + item["repo"])}<p>{text(item["summary"])}</p></li>'


def skill(group, names):
    return f"<div><dt>{text(group)}</dt><dd>{text(names)}</dd></div>"


def product_shot(lazy):
    """EVO PTT console with the phone in front. Lazy only where it starts below the fold."""
    loading = ' loading="lazy"' if lazy else ""
    console = "img/evo-ptt-dispatch-console"
    return (
        f'<div class="shot"><img src="{console}-1012.webp" '
        f'srcset="{console}-560.webp 560w,{console}-1012.webp 1012w" '
        f'sizes="(max-width:720px) 85vw,(max-width:1440px) 520px,30vw" width="1012" height="689"{loading} '
        'alt="EVO PTT web dispatch console with live team, SOS alerts and event history">'
        f'<img class="phone" src="img/evo-ptt-android-app-300.webp" width="300" height="541"{loading} '
        'alt="EVO PTT Android push-to-talk app while a user is talking"></div>'
    )


FOOTER = (
    '<footer><div class="in"><span>© 2026 Theofilos Chamalis</span><span>'
    '<a href="evo-ptt.html">How I built EVO PTT</a>'
    '<a href="https://evoptt.com/">EVO PTT push-to-talk</a>'
    '<a href="https://evolvium.evoptt.com/">Evolvium Solutions</a></span></div></footer>'
)
