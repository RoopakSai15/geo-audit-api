from datetime import datetime, timezone
from urllib.parse import urlparse
from typing import Any, Dict, Optional


def recommend_schema(page_data: Dict[str, Any]) -> Dict[str, Any]:
    page_type = page_data.get("page_type", "webpage")

    generators = {
        "article": _article_schema,
        "product": _product_schema,
        "organization": _organization_schema,
        "webpage": _webpage_schema,
    }
    generator = generators.get(page_type, _webpage_schema)

    schema = generator(page_data)

    if page_data.get("existing_schema"):
        schema["_audit_note"] = (
            "Existing JSON-LD detected on the page. Review and merge with this recommendation"
        )
    return schema


def _base_url(page_data: Dict) -> str:
    return page_data.get("url", "")


def _description(page_data: Dict) -> str:
    desc = page_data.get("meta_description")
    if desc:
        return desc
    body = page_data.get("body_text", "")

    return body[:160] + ("..." if len(body) > 160 else "")


def _title(page_data: Dict) -> str:
    return page_data.get("title") or "Untitled Page"


def _domain_name(page_data: Dict) -> str:
    domain = page_data.get("domain", "")

    parts = domain.replace("www.", "").split(".")
    return parts[0].capitalize() if parts else domain


def _article_schema(page_data: Dict) -> Dict[str, Any]:
    h1s = [h for h in page_data.get("headings", []) if len(h) > 10]
    headline = h1s[0] if h1s else _title(page_data)
    image = page_data.get("images", [None])[0]

    schema: Dict[str, Any] = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": headline[:110],  # schema.org max 110 chars
        "description": _description(page_data),
        "url": _base_url(page_data),
        "datePublished": _today_iso(),
        "dateModified": _today_iso(),
        "author": {
            "@type": "Organization",
            "name": _domain_name(page_data),
            "url": _origin(page_data),
        },
        "publisher": {
            "@type": "Organization",
            "name": _domain_name(page_data),
            "url": _origin(page_data),
            "logo": {
                "@type": "ImageObject",
                "url": f"{_origin(page_data)}/favicon.ico",
            },
        },
        "mainEntityOfPage": {
            "@type": "WebPage",
            "@id": _base_url(page_data),
        },
    }
    if image:
        schema["image"] = {"@type": "ImageObject", "url": image}
    return schema


def _product_schema(page_data: Dict) -> Dict[str, Any]:
    image = page_data.get("images", [None])[0]
    schema: Dict[str, Any] = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": _title(page_data),
        "description": _description(page_data),
        "url": _base_url(page_data),
        "brand": {
            "@type": "Brand",
            "name": _domain_name(page_data),
        },
        "offers": {
            "@type": "Offer",
            "url": _base_url(page_data),
            "priceCurrency": "USD",
            "price": "0.00",  # Placeholder — real price requires JS rendering or API
            "availability": "https://schema.org/InStock",
            "seller": {
                "@type": "Organization",
                "name": _domain_name(page_data),
            },
        },
    }
    if image:
        schema["image"] = image

    # LLM enhancement point: extract price, currency, availability from body_text
    # LLM enhancement point: extract review snippets for AggregateRating

    return schema


def _organization_schema(page_data: Dict) -> Dict[str, Any]:
    og = page_data.get("og_data", {})
    schema: Dict[str, Any] = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": og.get("site_name") or _domain_name(page_data),
        "url": _origin(page_data),
        "description": _description(page_data),
        "contactPoint": {
            "@type": "ContactPoint",
            "contactType": "customer service",
            "url": _base_url(page_data),
        },
        # LLM enhancement point: extract sameAs links (LinkedIn, Twitter, Wikidata)
        # from body_text or OG tags
    }
    logo = page_data.get("images", [None])[0]
    if logo:
        schema["logo"] = {"@type": "ImageObject", "url": logo}

    return schema


def _webpage_schema(page_data: Dict) -> Dict[str, Any]:
    return {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": _title(page_data),
        "description": _description(page_data),
        "url": _base_url(page_data),
        "isPartOf": {
            "@type": "WebSite",
            "name": _domain_name(page_data),
            "url": _origin(page_data),
        },
        "dateModified": _today_iso(),
    }


def _origin(page_data: Dict) -> str:
    url = page_data.get("url", "")
    parsed = urlparse(url)
    return f"{parsed.scheme}://{parsed.netloc}"


def _today_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")
