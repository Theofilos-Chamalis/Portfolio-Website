"""The map in the hero: the author's portrait pinned to Thessaloniki, linked to the city of each job.

Cities come from "place" in content.json. Everything is drawn in map units of a tenth of a degree.
"""
import json
from math import log, pi, tan
from pathlib import Path

from partials import slug, text

LAND = json.loads((Path(__file__).parent / "land-dots.json").read_text(encoding="utf-8"))
AREA, STEP = LAND["area"], LAND["step"]
HOME = {"lon": 22.94, "lat": 40.64}
EUROPE_WEST = -11.5  # left edge of the close-up on phones
CURVE = 0.2


def mercator(lat):
    return log(tan(pi / 4 + lat * pi / 360)) * 180 / pi


WIDTH = (AREA["east"] - AREA["west"]) * 10
HEIGHT = round((mercator(AREA["north"]) - mercator(AREA["south"])) * 10)


def position(place):
    return (place["lon"] - AREA["west"]) * 10, (mercator(AREA["north"]) - mercator(place["lat"])) * 10


def percent(x, y):
    return f"left:{x / WIDTH:.2%};top:{y / HEIGHT:.2%}"


def land():
    size = STEP * 10
    path = "".join(
        f"M{(column + 0.5) * size:g} {(row + 0.5) * size:g}h{(dots - 1) * size + 0.1:g}" for column, row, dots in LAND["runs"]
    )
    return f'<svg class="land" viewBox="0 0 {WIDTH} {HEIGHT}" aria-hidden="true"><path d="{path}" stroke-dasharray="0 {size:g}"/></svg>'


def is_far(place):
    return place["lon"] < EUROPE_WEST


def route(place):
    """Start, bend and end of the line from home to a city."""
    (hx, hy), (x, y) = position(HOME), position(place)
    distance = ((x - hx) ** 2 + (y - hy) ** 2) ** 0.5
    return (hx, hy), ((x + hx) / 2, (y + hy) / 2 - distance * CURVE), (x, y)


def height_at(place, lon):
    """Where the line to a far city leaves the close-up."""
    start, bend, end = route(place)
    edge = (lon - AREA["west"]) * 10
    t = min((i / 200 for i in range(201)), key=lambda t: abs((1 - t) ** 2 * start[0] + 2 * t * (1 - t) * bend[0] + t * t * end[0] - edge))
    return (1 - t) ** 2 * start[1] + 2 * t * (1 - t) * bend[1] + t * t * end[1]


def stop(job, edge):
    place = job["place"]
    start, bend, end = route(place)
    far = is_far(place)
    style, label = percent(*end), place["label"]
    if far:
        label += " far"
        style += f";--edge:{edge / HEIGHT:.2%}"
    points = " ".join(f"{x:.0f} {y:.0f}" for x, y in (start, bend, end)).split(" ", 2)
    return (
        f'<li><svg viewBox="0 0 {WIDTH} {HEIGHT}" aria-hidden="true">'
        f'<path d="M{points[0]} {points[1]}Q{points[2]}" pathLength="1"/><circle cx="{end[0]:.0f}" cy="{end[1]:.0f}" r="7"/></svg>'
        f'<a class="{label}" style="{style}" href="#{slug(job["company"])}"><b>{text(place["city"])}</b> {text(place["name"])}</a></li>'
    )


def world_map(jobs):
    jobs = [job for job in jobs if "place" in job]
    edge = min(height_at(job["place"], EUROPE_WEST) for job in jobs if is_far(job["place"]))
    stops = "".join(stop(job, edge) for job in jobs)
    return (
        f'<div class="map"><div class="world">{land()}<ul>{stops}</ul>'
        f'<div class="home" style="{percent(*position(HOME))}">'
        '<img src="img/theofilos-chamalis-portrait.webp" width="400" height="400" '
        'alt="Portrait of Theofilos Chamalis" fetchpriority="high"><p><b>Thessaloniki</b> Home base</p></div></div></div>'
    )
