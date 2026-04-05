import re
import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Optional, Any
from urllib.parse import urlparse, urljoin

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (compatible; GEOAuditBot/1.0; +https://geo-audit-api.example.com)"
    )
}
TIMEOUT = 10


def fetch_page_data(url: str) -> Dict[str, Any]:
    parsed = urlparse(url)
    if parsed.scheme not in ("https", "http"):
        raise ValueError(f"Url scheme must be http or https. got: {parsed.scheme!r}")

    try:
        resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT, allow_redirects=True)
        resp.raise_for_status()
    except requests.exceptions.Timeout:
        raise Exception("timed out")

    soup = BeautifulSoup(resp.text, "html.parser")

    title = _extract_title(soup)
    meta_description = _extract_meta_description(soup)
    headings = _extract_headings(soup)
    images = _extract_images(soup, url)
    og_data = _extract_og_data(soup)
    body_text = _extract_body_text(soup)
    existing_schema = _extract_existing_schema(soup)
    page_type = _infer_page_type(title, headings, body_text, og_data, url)

    return {
        "url": url,
        "title": title,
        "meta_description": meta_description,
        "headings": headings,
        "images": images,
        "og_data": og_data,
        "body_text": body_text,
        "existing_schema": existing_schema,
        "page_type": page_type,
        "domain": parsed.netloc,
    }


def _extract_title(soup: BeautifulSoup) -> Optional[str]:
    tag = soup.find("title")
    if tag and tag.string:
        return tag.string.strip()

    og = soup.find("meta", property="og:title")
    if og and og.get("content"):
        return og["content"].strip()
    return None


def _extract_meta_description(soup: BeautifulSoup) -> Optional[str]:
    tag = soup.find("meta", attrs={"name": "description"})
    if tag and tag.get("content"):
        return tag["content"].strip()

    og = soup.find("meta", property="og:description")
    if og and og.get("content"):
        return og["content"].strip()
    return None


def _extract_headings(soup: BeautifulSoup) -> List[str]:
    headings = []
    for level in ["h1", "h2", "h3"]:
        for tag in soup.find_all(level):
            text = tag.get_text(separator=" ", strip=True)
            if text:
                headings.append(text)
    return headings[:20]


def _extract_images(soup: BeautifulSoup, base_url: str) -> List[str]:
    images = []
    for img in soup.find_all("img", src=True):
        src = img["src"].strip()
        if not src or src.startswith("data:"):
            continue
        full_url = urljoin(base_url, src)
        images.append(full_url)
        if len(images) >= 5:
            break
    return images


def _extract_og_data(soup: BeautifulSoup) -> Dict[str, str]:
    og = {}
    for tag in soup.find_all("meta", property=re.compile(r"^og:")):
        key = tag.get("property", "").replace("og:", "")
        val = tag.get("content", "").strip()

        if key and val:
            og[key] = val
    return og


def _extract_body_text(soup: BeautifulSoup) -> str:
    for tag in soup.find_all(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()
    text = soup.get_text(separator=" ", strip=True)

    text = re.sub(r"\s+", " ", text)
    return text[:4000]


def _extract_existing_schema(soup: BeautifulSoup) -> List[Dict]:
    import json

    schemas = []
    for tag in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(tag.string or "")
            schemas.append(data)
        except Exception:
            pass
    return schemas


def _infer_page_type(
    title: Optional[str], headings: List[str], body_text: str, og_data: Dict, url: str
) -> str:

    og_type = og_data.get("type", "").lower()
    if og_type == "article":
        return "article"
    if og_type == "product":
        return "product"

    combined = " ".join(filter(None, [title, " ".join(headings), body_text])).lower()

    article_signals = [
        "published",
        "author",
        "by ",
        "read more",
        "posted on",
        "news",
        "blog",
        "story",
    ]
    product_signals = [
        "price",
        "buy now",
        "add to cart",
        "£",
        "$",
        "€",
        "shop",
        "product",
        "stock",
    ]
    org_signals = [
        "about us",
        "contact us",
        "our team",
        "careers",
        "mission",
        "founded",
        "headquarters",
    ]

    scores = {
        "article": sum(1 for s in article_signals if s in combined),
        "product": sum(1 for s in product_signals if s in combined),
        "organization": sum(1 for s in org_signals if s in combined),
    }

    best = max(scores, key=scores.get)
    if scores[best] >= 2:
        return best

    path = urlparse(url).path.lower()
    if any(p in path for p in ["/blog/", "/news/", "/article/", "/post/"]):
        return "article"
    if any(p in path for p in ["/product/", "/shop/", "/store/", "/item/"]):
        return "product"
    if any(p in path for p in ["/about/", "/company/", "/team/"]):
        return "organization"
    return "webpage"
