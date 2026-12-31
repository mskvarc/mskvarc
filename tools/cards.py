"""Draws the library cards and writes their markup into README.md.

Run from anywhere: python3 tools/cards.py
"""

import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "tools" / "icons"
CARDS = ROOT / "assets" / "cards"
README = ROOT / "README.md"
OWNER = "https://github.com/mskvarc"

# A card stretches to the width the README gives it. HEIGHT includes GAP, the space to the next row.
# A card loaded with #gap leaves GAP free on its right too, for the space to its neighbour.
HEIGHT, GAP = 148, 4
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "light": "--card:#f5f9ff;--border:#c9dbf2;--name:#0b2447;--text:#475a76;--standard:#1259b8",
    "dark": "--card:#0d1c36;--border:#234575;--name:#eaf2ff;--text:#a5b8d6;--standard:#77b1f8",
}

# For a reader who forces a theme, GitHub's script replaces the whole media rule of every <source>
# that says "prefers-color-scheme: dark", and the widths would go with it. It doesn't recognise the
# rule without the space, so these cards follow the system theme. A @media rule inside the SVG is no
# way out: Safari then picks a theme per card at random.
DARK = "(prefers-color-scheme:dark)"

# Widths follow GitHub's profile column. It is 846 px from a 1280 px window up, and it drops from
# 685 px to 398 px at 768 px, where the sidebar appears. Each layout has its windows and the width of
# the first, second and third card of a group, then the positions that leave a gap on their right.
# In two columns the third card is as wide as the first, which it stands under. A space of about
# 4 px stands between two cards, so a row adds up to a little less than 100%. ONE comes first: it is
# the layout to end up with if GitHub's script ever does take the media rules away.
ONE = ["(max-width: 639px)", "(min-width: 768px) and (max-width: 919px)"], ("100%", "100%", "100%"), ()
TWO = ["(min-width: 920px)", "(min-width: 640px) and (max-width: 767px)"], ("49.8%", "49.1%", "49.8%"), (0, 2)
THREE = ["(min-width: 1280px)"], ("33%", "33%", "32.5%"), (0, 1)
LAYOUTS = (ONE, THREE, TWO)

# name, icon, description (three lines at most, about 110 characters), standards
GROUPS = {
    "NGSI-LD and open data": [
        ("ngsi-ld", "cube-transparent", "Read, write and subscribe to entities in any NGSI-LD broker, with types that follow the spec", "NGSI-LD v1.9.1"),
        ("ckan", "building-library", "Search, publish and download datasets on open data portals that run CKAN, and query their tables", "CKAN action API"),
        ("cefact-units", "scale", "Look up codes for units, such as KGM for the kilogram, with names, symbols and conversions", "UN/CEFACT Rec. 20 · Rec. 21"),
    ],
    "Identifiers": [
        ("iri-rs", "link", "Parse, resolve and compare URIs, and IRIs with characters beyond ASCII, as in example.org/café", "RFC 3986 · RFC 3987"),
        ("urn-rs", "finger-print", "Parse, compare and build URNs such as urn:isbn:0451450523, lasting names for books and other things", "RFC 8141"),
        ("pct", "receipt-percent", "Encode, check and decode escapes like %20, with the rules for URIs, forms and HTTP headers built in", "RFC 3986 · RFC 8187"),
    ],
    "JSON and linked data": [
        ("jstrict", "code-bracket", "Read and write JSON without losing member order, duplicate keys or the last zero of 0.10", "RFC 8259 · RFC 8785"),
        ("jsonld", "puzzle-piece", "Expand, compact and flatten JSON-LD, turn it into RDF, and derive it from your own Rust types", "JSON-LD 1.1"),
        ("lekton", "share", "Load, search and compare RDF, and write it in a canonical form that you can hash or sign", "RDF 1.1 · RDFC-1.0"),
    ],
    "Values": [
        ("endonym", "language", "Check tags such as pt-BR against the IANA registry, and find the best translation for a reader", "RFC 5646 · RFC 4647"),
        ("tempora", "clock", "Read, compare and convert durations such as P3Y6M4D, without rounding a single digit", "ISO 8601 · XSD 1.1"),
        ("xsd-rs", "check-badge", "Check and compare dates, decimals and the other XML Schema types, or define types of your own", "XSD 1.1 · all 49 datatypes"),
    ],
}


def card(name, icon, description, standard, colours):
    paths = "".join(re.findall(r"<path[^>]*/>", (ICONS / f"{icon}.svg").read_text()))
    # Tokens such as NGSI-LD and example.org/café stay in one piece.
    body = re.sub(r"\S*[-/:]\S*", lambda m: f"<span>{m[0]}</span>", escape(description))
    # Firefox lays a stretching SVG out in device pixels, so a px length halves on a Retina screen.
    # --u is one pixel of the card's height as the browser counts it, and every length is made of it.
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
<style>
.card {{ {colours}; --u: calc(100vh / {HEIGHT}); box-sizing: border-box; height: calc({HEIGHT - GAP} * var(--u)); padding: calc(13 * var(--u)); border: calc(1 * var(--u)) solid var(--border); border-radius: calc(10 * var(--u)); background: var(--card); color: var(--text); font: calc(13 * var(--u))/calc(18 * var(--u)) {FONT} }}
.card:target {{ margin-right: calc({GAP} * var(--u)) }}
@media (max-aspect-ratio: 265/{HEIGHT}) {{ .card {{ font-size: calc(12 * var(--u)) }} }}
.head {{ display: flex; align-items: center; height: calc(32 * var(--u)); margin-bottom: calc(8 * var(--u)); color: var(--name); font: 600 calc(15 * var(--u)) {MONO} }}
.head svg {{ width: calc(20 * var(--u)); height: calc(20 * var(--u)); margin-right: calc(10 * var(--u)); padding: calc(6 * var(--u)); border-radius: calc(8 * var(--u)); background: #1769d5; fill: none; stroke: #fff; stroke-width: 1.6 }}
.body {{ height: calc(54 * var(--u)); margin-bottom: calc(6 * var(--u)) }}
.body span {{ white-space: nowrap }}
.standard {{ color: var(--standard); font-size: calc(11.5 * var(--u)); font-weight: 600 }}
</style>
<foreignObject width="100%" height="100%"><div xmlns="http://www.w3.org/1999/xhtml" class="card" id="gap"><div class="head"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">{paths}</svg>{escape(name)}</div><div class="body">{body}</div><div class="standard">{escape(standard)}</div></div></foreignObject>
</svg>
"""


def markup(position, name, description, standard):
    image = f"assets/cards/{name}"
    alt = escape(f"{name}. {description}. {standard}")
    sources = "".join(
        f'<source media="{", ".join(window + condition for window in windows)}"'
        f' srcset="{image}-{theme}.svg{"#gap" if position in gaps else ""}" width="{widths[position]}" height="{HEIGHT}">'
        for theme, condition in (("dark", f" and {DARK}"), ("light", ""))
        for windows, widths, gaps in LAYOUTS
    )
    # One line: whitespace inside the link would be drawn as an underlined space.
    return (
        f'<a href="{OWNER}/{name}"><picture>'
        f'{sources}'
        f'<img src="{image}-light.svg" width="100%" height="{HEIGHT}" alt="{alt}">'
        f"</picture></a>"
    )


def main():
    CARDS.mkdir(parents=True, exist_ok=True)
    blocks = []
    for title, crates in GROUPS.items():
        for name, icon, description, standard in crates:
            for theme, colours in THEMES.items():
                (CARDS / f"{name}-{theme}.svg").write_text(card(name, icon, description, standard, colours))
        cards = "\n".join(
            markup(position, name, description, standard) for position, (name, _, description, standard) in enumerate(crates)
        )
        blocks.append(f"**{title}**\n\n<p>\n{cards}\n</p>")

    start, end = "<!-- cards -->", "<!-- /cards -->"
    before, rest = README.read_text().split(start)
    _, after = rest.split(end)
    README.write_text(before + start + "\n\n" + "\n\n".join(blocks) + "\n\n" + end + after)


if __name__ == "__main__":
    main()
