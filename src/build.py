"""Builds index.html and evo-ptt.html in the repo root. Run: python3 src/build.py

Needs only Python 3. CSS and JavaScript are inlined, so each page is a single request plus images and the font.
"""
import hashlib
import json
import re
from pathlib import Path

import partials
import structured_data
from world_map import world_map

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent


def read(path):
    return (SRC / path).read_text(encoding="utf-8")


def minify_css(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,])\s*", r"\1", css)
    css = re.sub(r":\s+", ":", css)
    return css.replace(";}", "}").strip()


def minify_js(js):
    """Drops comment lines and indentation. Line breaks stay, so no semicolon rules are at risk."""
    lines = (line.strip() for line in js.splitlines())
    return "\n".join(line for line in lines if line and not line.startswith("//"))


def minify_html(html):
    """Joins indented lines. A line break between inline elements still counts as one space."""
    return re.sub(r"\s*\n\s*", "\n", html)


def add_versions(page):
    """Adds ?v=<content hash> to local files, so browsers can keep them for a year and still see every change."""

    def versioned(match):
        path = match[0]
        return f"{path}?v={hashlib.sha256((ROOT / path).read_bytes()).hexdigest()[:8]}"

    return re.sub(r"(?<![\w/.-])(?:(?:img|images|fonts)/[\w.-]+|favicon\.ico)", versioned, page)


def json_ld(data):
    return f'<script type="application/ld+json">{data}</script>'


def inline_script(*files):
    return f'<script>{"".join(minify_js(read(f"scripts/{file}")) for file in files)}</script>'


def render(template, values):
    page = minify_html(read(f"templates/{template}"))
    for name, value in values.items():
        placeholder = "{{" + name + "}}"
        if placeholder not in page:
            raise ValueError(f"{template} has no {placeholder}")
        page = page.replace(placeholder, value)
    missing = re.findall(r"{{\w+}}", page)
    if missing:
        raise ValueError(f"{template} has placeholders with no value: {missing}")
    page = add_versions(page)
    (ROOT / template).write_text(page, encoding="utf-8")
    print(f"{template}: {len(page.encode())} bytes")


def main():
    content = json.loads(read("content.json"))
    shared = {
        "STYLES": f'<style>{minify_css(read("styles/site.css"))}</style>',
        "FOOTER": partials.FOOTER,
    }

    render("index.html", {
        **shared,
        "STRUCTURED_DATA": json_ld(structured_data.HOME),
        "SCRIPTS": inline_script("navigation.js", "contact-form.js"),
        "MAP": world_map(content["jobs"]),
        "PRODUCT_SHOT": partials.product_shot(lazy=True),
        "JOBS": "".join(map(partials.job, content["jobs"])),
        "EARLIER_JOBS": "".join(map(partials.job, content["earlier_jobs"])),
        "PROJECTS": "".join(map(partials.project, content["projects"])),
        "OPEN_SOURCE": "".join(map(partials.repository, content["open_source"])),
        "SKILLS": "".join(partials.skill(group, names) for group, names in content["skills"].items()),
    })
    render("evo-ptt.html", {
        **shared,
        "STRUCTURED_DATA": json_ld(structured_data.EVO_PTT),
        "PRODUCT_SHOT": partials.product_shot(lazy=False),
    })


if __name__ == "__main__":
    main()
