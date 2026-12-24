"""Add search metadata to the HTML files in the Research Pages artifact."""

import re
import sys
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote
from xml.etree import ElementTree as ET

BASE = "https://biotechvision.co.uk/research/"
SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"


class Head(HTMLParser):
    def __init__(self, document):
        super().__init__()
        self.in_head = False
        self.canonicals = []
        self.indexable = True
        self.feed(document)

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "head":
            self.in_head = True
        if not self.in_head:
            return
        if tag == "link" and "canonical" in (attrs.get("rel") or "").lower().split():
            self.canonicals.append(attrs.get("href"))
        if tag == "meta":
            if (attrs.get("http-equiv") or "").lower() == "refresh":
                self.indexable = False
            if (attrs.get("name") or "").lower() in {"robots", "googlebot"}:
                directives = re.split(r"[\s,]+", (attrs.get("content") or "").lower())
                if {"noindex", "none"}.intersection(directives):
                    self.indexable = False

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False


def main(stage):
    if not (stage / "index.html").is_file():
        raise ValueError("The Pages artifact is missing its library index")

    sitemap = ET.Element("urlset", xmlns=SITEMAP_NS)
    for file in sorted(stage.glob("*.html")):
        url = BASE if file.name == "index.html" else BASE + quote(file.name)
        html = file.read_text(encoding="utf-8")
        head = Head(html)
        if not head.indexable:
            continue
        if head.canonicals and head.canonicals != [url]:
            raise ValueError(f"Unexpected canonical in {file.name}: {head.canonicals}")
        if not head.canonicals:
            canonical = f'  <link rel="canonical" href="{escape(url, quote=True)}">\n'
            html, inserted = re.subn(r"</head\s*>", lambda match: canonical + match[0], html, count=1, flags=re.IGNORECASE)
            if not inserted:
                raise ValueError(f"Missing head in {file.name}")
            file.write_text(html, encoding="utf-8")
        ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = url

    ET.indent(sitemap)
    ET.ElementTree(sitemap).write(stage / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    print(f"Wrote Research search metadata for {len(sitemap)} sitemap URLs")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
