"""Check static page routes, assets, anchors, social metadata and sitemap."""
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

from src.metadata import DESCRIPTIONS, ORIGIN, url

out = Path(__file__).resolve().parent / "out"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path, self.ids, self.links, self.meta = path, set(), [], {}
        self.canonical = None
        self.schema = None
        self.feed(path.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            assert d["id"] not in self.ids, (self.path, d["id"])
            self.ids.add(d["id"])
        if tag == "link" and d.get("rel") == "canonical":
            self.canonical = d["href"]
        if tag == "meta":
            self.meta[d.get("name", d.get("property"))] = d.get("content")
        if tag == "script" and d.get("type") == "application/ld+json":
            self.schema = True
        for key in ("href", "src"):
            if key in d:
                self.links.append(d[key])

    def handle_data(self, data):
        if self.schema is True:
            self.schema = json.loads(data)


def check():
    pages = {f.name: Page(f) for f in out.glob("*.html")}
    assert set(pages) == {key + ".html" for key in DESCRIPTIONS}
    for key, desc in DESCRIPTIONS.items():
        page = pages[key + ".html"]
        assert page.canonical == page.meta["og:url"] == page.schema["url"] == url(key)
        assert page.meta["description"] == desc == page.meta["og:description"]
        assert page.meta["twitter:image"] == page.meta["og:image"]
        for href in page.links + [page.meta["og:image"]]:
            u = urlsplit(href)
            if u.scheme or u.netloc:
                assert u.scheme == "https" and u.hostname, href
                if u.hostname != urlsplit(ORIGIN).hostname:
                    continue
            path = u.path.lstrip("/") or ("index.html" if u.path else page.path.name)
            assert (out / path).is_file(), (key, href)
            if u.fragment:
                assert u.fragment in pages[path].ids, (key, href)
    assert pages["basalt-sim.html"].schema["@type"] == "BlogPosting"
    assert (out / "robots.txt").read_text().endswith(ORIGIN + "/sitemap.xml\n")
    sitemap = ElementTree.parse(out / "sitemap.xml")
    assert {e.text for e in sitemap.findall(".//{*}loc")} == {url(k) for k in DESCRIPTIONS}
    print(f"{len(pages)} pages checked")


if __name__ == "__main__":
    check()
