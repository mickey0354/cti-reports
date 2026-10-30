#!/usr/bin/env python3
"""Download an article URL and save its readable body as Markdown."""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from dataclasses import dataclass, field
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from typing import Union
from urllib.parse import urljoin, urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener


Node = Union["Element", str]
IGNORED_TAGS = {"script", "style", "noscript", "svg", "iframe", "canvas", "form", "button"}
VOID_TAGS = {"area", "base", "br", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
NOISE_WORDS = {"nav", "menu", "footer", "header", "sidebar", "advert", "ad-", "cookie", "share", "related", "comment", "breadcrumb", "toc"}
MAX_RESPONSE_BYTES = 10 * 1024 * 1024
ALLOWED_SCHEMES = {"http", "https"}


@dataclass
class Element:
    tag: str
    attrs: dict[str, str] = field(default_factory=dict)
    children: list[Node] = field(default_factory=list)
    parent: "Element | None" = None


class TreeBuilder(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.root = Element("document")
        self.current = self.root

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        node = Element(tag, {key.lower(): value or "" for key, value in attrs}, parent=self.current)
        self.current.children.append(node)
        if tag not in VOID_TAGS:
            self.current = node

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        if tag not in VOID_TAGS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        node = self.current
        while node.parent is not None:
            if node.tag == tag:
                self.current = node.parent
                return
            node = node.parent

    def handle_data(self, data: str) -> None:
        if data.strip():
            self.current.children.append(data)


def walk(node: Node):
    if isinstance(node, str):
        return
    yield node
    for child in node.children:
        yield from walk(child)


def text_content(node: Node, include_links: bool = True) -> str:
    if isinstance(node, str):
        return node
    if node.tag in IGNORED_TAGS or not include_links and node.tag == "a":
        return ""
    return " ".join(text_content(child, include_links) for child in node.children)


def is_noise(node: Element) -> bool:
    if node.tag in IGNORED_TAGS | {"nav", "aside", "footer"}:
        return True
    identifiers = re.findall(r"[a-z0-9]+", f"{node.attrs.get('id', '')} {node.attrs.get('class', '')}".lower())
    return any(word in identifiers for word in NOISE_WORDS)


def select_article(root: Element) -> Element:
    candidates = [node for node in walk(root) if node.tag in {"article", "main", "section", "div", "body"} and not is_noise(node)]
    if not candidates:
        return root

    def score(node: Element) -> float:
        body = len(re.sub(r"\s+", " ", text_content(node)))
        non_link_text = len(re.sub(r"\s+", " ", text_content(node, include_links=False)))
        paragraphs = sum(1 for descendant in walk(node) if descendant.tag == "p")
        headings = sum(1 for descendant in walk(node) if descendant.tag in {"h1", "h2", "h3", "h4", "h5", "h6"})
        bonus = 500 if node.tag == "article" else 300 if node.tag == "main" else 0
        semantic = f"{node.attrs.get('class', '')} {node.attrs.get('id', '')}"
        if re.search(r"\b(?:article|content|post|entry|story)\b", semantic, re.I):
            bonus += 250
        # リンクだけで構成された一覧より、段落の多い本文を選ぶ。
        return non_link_text - (body - non_link_text) * 1.5 + paragraphs * 120 + headings * 40 + bonus

    return max(candidates, key=score)


def normalize(value: str) -> str:
    return re.sub(r"\s+", " ", value)


def escape_text(value: str) -> str:
    """Escape characters that would accidentally create inline Markdown."""
    return value.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")


def fenced_code(value: str) -> str:
    longest = max((len(run) for run in re.findall(r"`+", value)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}\n{value.rstrip()}\n{fence}\n\n"


def render(node: Node, base_url: str, list_depth: int = 0) -> str:
    if isinstance(node, str):
        return escape_text(normalize(node))
    if is_noise(node):
        return ""
    inner = "".join(render(child, base_url, list_depth) for child in node.children)
    tag = node.tag
    if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
        return f"{'#' * int(tag[1])} {inner.strip()}\n\n" if inner.strip() else ""
    if tag == "p":
        return f"{inner.strip()}\n\n" if inner.strip() else ""
    if tag == "br":
        return "\n"
    if tag == "hr":
        return "---\n\n"
    if tag == "blockquote":
        return "\n".join(f"> {line}" for line in inner.splitlines() if line.strip()) + "\n\n"
    if tag == "pre":
        raw = text_content(node).strip("\n")
        return fenced_code(raw) if raw.strip() else ""
    if tag == "code":
        return f"`{inner.strip()}`" if inner.strip() else ""
    if tag == "a":
        href = node.attrs.get("href", "")
        absolute_url = urljoin(base_url, href)
        label = inner.strip()
        return f"[{label}](<{absolute_url.replace('>', '%3E')}>)" if label and href else label
    if tag == "li":
        prefix = "  " * max(list_depth - 1, 0) + "- "
        return f"{prefix}{inner.strip()}\n" if inner.strip() else ""
    if tag in {"ul", "ol"}:
        items = [child for child in node.children if isinstance(child, Element) and child.tag == "li"]
        rendered_items = []
        for number, child in enumerate(items, start=1):
            rendered = render(child, base_url, list_depth + 1)
            if tag == "ol":
                indent = "  " * max(list_depth, 0)
                rendered = re.sub(rf"^{re.escape(indent)}- ", f"{indent}{number}. ", rendered, count=1)
            rendered_items.append(rendered)
        rendered = "".join(rendered_items)
        return f"{rendered}\n" if rendered else ""
    return inner


def html_to_markdown(html: str, url: str) -> str:
    parser = TreeBuilder()
    parser.feed(html)
    article = select_article(parser.root)
    markdown = render(article, url)
    markdown = re.sub(r"[ \t]+\n", "\n", markdown)
    markdown = re.sub(r"\n{3,}", "\n\n", markdown).strip()
    if not markdown:
        raise ValueError("記事本文を抽出できませんでした")
    return markdown + "\n"


def validate_url(url: str) -> None:
    parsed = urlparse(url)
    if parsed.scheme.lower() not in ALLOWED_SCHEMES or not parsed.netloc:
        raise ValueError("http または https の完全な URL を指定してください")


class SafeRedirectHandler(HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, msg, headers, newurl):
        validate_url(newurl)
        return super().redirect_request(request, fp, code, msg, headers, newurl)


def detect_charset(data: bytes, header_charset: str | None) -> str:
    if header_charset:
        return header_charset
    if data.startswith(b"\xef\xbb\xbf"):
        return "utf-8-sig"
    head = data[:8192]
    match = re.search(rb"<meta[^>]+charset\s*=\s*['\"]?\s*([a-zA-Z0-9._-]+)", head, re.I)
    if not match:
        match = re.search(rb"<meta[^>]+content\s*=\s*['\"][^>]*charset\s*=\s*([a-zA-Z0-9._-]+)", head, re.I)
    return match.group(1).decode("ascii") if match else "utf-8"


def fetch(url: str) -> str:
    validate_url(url)
    request = Request(url, headers={"User-Agent": "WebReader/0.2"})
    opener = build_opener(SafeRedirectHandler())
    with opener.open(request, timeout=20) as response:
        content_type = response.headers.get_content_type()
        if content_type not in {"text/html", "application/xhtml+xml"}:
            raise ValueError(f"HTML ではないコンテンツです: {content_type}")
        data = response.read(MAX_RESPONSE_BYTES + 1)
        if len(data) > MAX_RESPONSE_BYTES:
            raise ValueError(f"レスポンスが上限（{MAX_RESPONSE_BYTES // 1024 // 1024}MB）を超えています")
        charset = detect_charset(data, response.headers.get_content_charset())
        try:
            return data.decode(charset, errors="replace")
        except LookupError:
            return data.decode("utf-8", errors="replace")


def output_path(output: Path) -> Path:
    output.parent.mkdir(parents=True, exist_ok=True)
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description="URL の記事本文を Markdown で保存します")
    parser.add_argument("url", help="取得する記事の URL")
    parser.add_argument("-o", "--output",
        type=Path,
        default=Path("tmp/article.md"),
        help="出力ファイルパス（既定: ./tmp/article.md）"
    )
    args = parser.parse_args()
    try:
        markdown = html_to_markdown(fetch(args.url), args.url)
        destination = output_path(args.output)
        destination.write_text(markdown, encoding="utf-8")
    except (OSError, ValueError) as error:
        print(f"エラー: {error}", file=sys.stderr)
        return 1
    print(destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
