<a href="https://github.com/mskvarc/andromeda">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/city-banner-dark.png">
    <img src="assets/city-banner-light.png" alt="Andromeda, an NGSI-LD context broker. An isometric city whose buildings, sensors and vehicles are joined by data paths" width="100%">
  </picture>
</a>

## [Andromeda](https://github.com/mskvarc/andromeda)

An NGSI-LD context broker written in Rust. It covers the whole v1.9.1 API, tells you why when it refuses a request, and needs only PostgreSQL. Cities, ports, campuses and factories can use it to share live data and its history between systems that different people build.

[Try it](https://github.com/mskvarc/andromeda#try-it) · [Documentation](https://andromeda.skvarc.com) · [Releases](https://github.com/mskvarc/andromeda/releases)

## Rust libraries

Most of these exist because Andromeda needed them. All of them work without it.

<!-- cards -->

**NGSI-LD and open data**

<p>
<a href="https://github.com/mskvarc/ngsi-ld"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/ngsi-ld-dark.svg"><img src="assets/cards/ngsi-ld-light.svg" width="274" alt="ngsi-ld. Read, write and subscribe to entities in any NGSI-LD broker, with types that follow the spec. NGSI-LD v1.9.1"></picture></a>&nbsp;
<a href="https://github.com/mskvarc/ckan"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/ckan-dark.svg"><img src="assets/cards/ckan-light.svg" width="274" alt="ckan. Search, publish and download datasets on open data portals that run CKAN, and query their tables. CKAN action API"></picture></a>&nbsp;
<a href="https://github.com/mskvarc/cefact-units"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/cefact-units-dark.svg"><img src="assets/cards/cefact-units-light.svg" width="274" alt="cefact-units. Look up codes for units, such as KGM for the kilogram, with names, symbols and conversions. UN/CEFACT Rec. 20 · Rec. 21"></picture></a>
</p>

**Identifiers**

<p>
<a href="https://github.com/mskvarc/iri-rs"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/iri-rs-dark.svg"><img src="assets/cards/iri-rs-light.svg" width="274" alt="iri-rs. Parse, resolve and compare URIs, and IRIs with characters beyond ASCII, as in example.org/café. RFC 3986 · RFC 3987"></picture></a>&nbsp;
<a href="https://github.com/mskvarc/urn-rs"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/urn-rs-dark.svg"><img src="assets/cards/urn-rs-light.svg" width="274" alt="urn-rs. Parse, compare and build URNs such as urn:isbn:0451450523, lasting names for books and other things. RFC 8141"></picture></a>&nbsp;
<a href="https://github.com/mskvarc/pct"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/pct-dark.svg"><img src="assets/cards/pct-light.svg" width="274" alt="pct. Encode, check and decode escapes like %20, with the rules for URIs, forms and HTTP headers built in. RFC 3986 · RFC 8187"></picture></a>
</p>

**JSON and linked data**

<p>
<a href="https://github.com/mskvarc/jstrict"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/jstrict-dark.svg"><img src="assets/cards/jstrict-light.svg" width="274" alt="jstrict. Read and write JSON without losing member order, duplicate keys or the last zero of 0.10. RFC 8259 · RFC 8785"></picture></a>&nbsp;
<a href="https://github.com/mskvarc/jsonld"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/jsonld-dark.svg"><img src="assets/cards/jsonld-light.svg" width="274" alt="jsonld. Expand, compact and flatten JSON-LD, turn it into RDF, and derive it from your own Rust types. JSON-LD 1.1"></picture></a>&nbsp;
<a href="https://github.com/mskvarc/lekton"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/lekton-dark.svg"><img src="assets/cards/lekton-light.svg" width="274" alt="lekton. Load, search and compare RDF, and write it in a canonical form that you can hash or sign. RDF 1.1 · RDFC-1.0"></picture></a>
</p>

**Values**

<p>
<a href="https://github.com/mskvarc/endonym"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/endonym-dark.svg"><img src="assets/cards/endonym-light.svg" width="274" alt="endonym. Check tags such as pt-BR against the IANA registry, and find the best translation for a reader. RFC 5646 · RFC 4647"></picture></a>&nbsp;
<a href="https://github.com/mskvarc/tempora"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/tempora-dark.svg"><img src="assets/cards/tempora-light.svg" width="274" alt="tempora. Read, compare and convert durations such as P3Y6M4D, without rounding a single digit. ISO 8601 · XSD 1.1"></picture></a>&nbsp;
<a href="https://github.com/mskvarc/xsd-rs"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/xsd-rs-dark.svg"><img src="assets/cards/xsd-rs-light.svg" width="274" alt="xsd-rs. Check and compare dates, decimals and the other XML Schema types, or define types of your own. XSD 1.1 · all 49 datatypes"></picture></a>
</p>

<!-- /cards -->

## About

I build all of this in my free time. At work I also develop [Cassiopeia](https://github.com/vela-tools/cassiopeia), which turns data from common formats into NGSI-LD entities, and [Libra](https://github.com/vela-tools/libra), an authorisation proxy for context brokers. Both are open source.
