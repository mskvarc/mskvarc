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

# GitHub's profile column is 846 px wide on a desktop: three cards and two gaps of about 9 px.
WIDTH, HEIGHT = 274, 144
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "light": dict(card="#f5f9ff", border="#c9dbf2", tile="#1769d5", name="#0b2447", text="#475a76", standard="#1259b8"),
    "dark": dict(card="#0d1c36", border="#234575", tile="#1769d5", name="#eaf2ff", text="#a5b8d6", standard="#77b1f8"),
}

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


def card(name, icon, description, standard, theme):
    paths = "".join(re.findall(r"<path[^>]*/>", (ICONS / f"{icon}.svg").read_text()))
    # The browser wraps the text, so it fills the card in whatever font the reader has.
    # Tokens such as NGSI-LD and example.org/café stay in one piece.
    body = re.sub(r"\S*[-/:]\S*", lambda m: f'<span style="white-space:nowrap">{m[0]}</span>', escape(description))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" font-family="{FONT}">
<rect x=".5" y=".5" width="{WIDTH - 1}" height="{HEIGHT - 1}" rx="9.5" fill="{theme['card']}" stroke="{theme['border']}"/>
<rect x="14" y="14" width="32" height="32" rx="8" fill="{theme['tile']}"/>
<g transform="translate(20 20) scale(.8333)" fill="none" stroke="#fff" stroke-width="1.6">{paths}</g>
<text x="56" y="35" font-family="{MONO}" font-size="15" font-weight="600" fill="{theme['name']}">{escape(name)}</text>
<foreignObject x="14" y="54" width="{WIDTH - 28}" height="56"><div xmlns="http://www.w3.org/1999/xhtml" style="font-size:13px;line-height:18px;text-wrap:pretty;color:{theme['text']}">{body}</div></foreignObject>
<text x="14" y="{HEIGHT - 16}" font-size="11.5" font-weight="600" fill="{theme['standard']}">{escape(standard)}</text>
</svg>
"""


def markup(name, description, standard):
    alt = escape(f"{name}. {description}. {standard}")
    # One line: whitespace inside the link would be drawn as an underlined space.
    return (
        f'<a href="{OWNER}/{name}"><picture>'
        f'<source media="(prefers-color-scheme: dark)" srcset="assets/cards/{name}-dark.svg">'
        f'<img src="assets/cards/{name}-light.svg" width="{WIDTH}" alt="{alt}">'
        f"</picture></a>"
    )


def main():
    CARDS.mkdir(parents=True, exist_ok=True)
    blocks = []
    for title, crates in GROUPS.items():
        for name, icon, description, standard in crates:
            for theme, colours in THEMES.items():
                (CARDS / f"{name}-{theme}.svg").write_text(card(name, icon, description, standard, colours))
        cards = "&nbsp;\n".join(markup(name, description, standard) for name, _, description, standard in crates)
        blocks.append(f"**{title}**\n\n<p>\n{cards}\n</p>")

    start, end = "<!-- cards -->", "<!-- /cards -->"
    before, rest = README.read_text().split(start)
    _, after = rest.split(end)
    README.write_text(before + start + "\n\n" + "\n\n".join(blocks) + "\n\n" + end + after)


if __name__ == "__main__":
    main()
