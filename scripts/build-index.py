"""Add new standalone research articles to the public library."""
from datetime import date
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
START = "          <!-- generated articles:start -->"
END = "          <!-- generated articles:end -->"


class ArticleHTML(HTMLParser):
    def __init__(self, document):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.meta = {}
        self.links = set()
        self.in_title = False
        self.feed(document)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta" and attrs.get("name") and attrs.get("content"):
            self.meta[attrs["name"].lower()] = attrs["content"].strip()
        elif tag == "a" and attrs.get("href"):
            url = urlsplit(attrs["href"])
            if not url.scheme and not url.netloc:
                self.links.add(unquote(url.path.removeprefix("./")))

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data


def article_card(path):
    article = ArticleHTML(path.read_text(encoding="utf-8"))
    fields = {
        "title": article.title.strip(),
        "description": article.meta.get("description"),
        "evidence-cut-off": article.meta.get("evidence-cut-off"),
    }
    missing = [name for name, value in fields.items() if not value]
    if missing:
        raise ValueError(f"{path.name} is missing article metadata: {', '.join(missing)}")
    title, summary, cutoff = (escape(value) for value in fields.values())
    if len(cutoff) == 10 and cutoff[4] == "-":
        cutoff = date.fromisoformat(cutoff).strftime("%d %B %Y").lstrip("0")
    url = quote(path.name)
    return f"""          <article class="card">
            <h3>{title}</h3>
            <div class="meta"><span>Evidence cut-off {cutoff}</span></div>
            <p>{summary}</p>
            <div class="card-actions">
              <a class="link-btn primary" href="{url}">Read article</a>
              <a href="https://github.com/rsalek/research/blob/main/{url}">View HTML source</a>
            </div>
          </article>"""


def main():
    index = ROOT / "index.html"
    original = index.read_text(encoding="utf-8")
    if original.count(START) != 1 or original.count(END) != 1:
        raise ValueError("Expected one generated article block in index.html")
    before, _, remainder = original.partition(START)
    _, found, after = remainder.partition(END)
    if not found:
        raise ValueError("Generated article markers are out of order")
    curated = ArticleHTML(before + after).links
    articles = sorted(ROOT.glob("*.html"), key=lambda path: path.name, reverse=True)
    cards = [
        article_card(path)
        for path in articles
        if path != index and path.name not in curated and not path.name.startswith("el-nino-")
    ]
    generated = "\n".join([START, *cards, END])
    rendered = before + generated + after
    if rendered != original:
        index.write_text(rendered, encoding="utf-8")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        raise SystemExit(str(error)) from error
