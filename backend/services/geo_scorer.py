from typing import Any, Dict, List, Tuple


def compute_geo_score(
    page_data: Dict[str, Any],
    schema_block: Dict[str, Any],
) -> Tuple[int, List[Dict], List[str]]:
    """
    Returns (score, geo_signals, recommendations).
    score: int 0–100
    geo_signals: list of GeoSignal-compatible dicts
    recommendations: list of human-readable tips
    """
    signals = []
    total_weight = 0
    earned_weight = 0

    def add_signal(signal, status, impact, detail, weight, earned):
        nonlocal total_weight, earned_weight
        signals.append(
            {
                "signal": signal,
                "status": status,
                "impact": impact,
                "detail": detail,
            }
        )
        total_weight += weight
        earned_weight += earned

    # ── 1. Page Title ──────────────────────────────────────────────────
    title = page_data.get("title")
    weight = 10
    if title and 30 <= len(title) <= 65:
        add_signal(
            "Page Title",
            "present",
            "high",
            f"Title present and well-sized ({len(title)} chars). Ideal for AI snippet extraction.",
            weight,
            weight,
        )
    elif title:
        add_signal(
            "Page Title",
            "partial",
            "high",
            f"Title present but length is {len(title)} chars (ideal: 30–65). May be truncated in AI citations.",
            weight,
            weight * 0.6,
        )
    else:
        add_signal(
            "Page Title",
            "missing",
            "high",
            "No <title> tag detected. AI engines cannot identify this page's topic.",
            weight,
            0,
        )

    # ── 2. Meta Description ────────────────────────────────────────────
    meta = page_data.get("meta_description")
    weight = 15
    if meta and 50 <= len(meta) <= 160:
        add_signal(
            "Meta Description",
            "present",
            "high",
            f"Well-formed meta description ({len(meta)} chars). High chance of being used as AI answer snippet.",
            weight,
            weight,
        )
    elif meta:
        add_signal(
            "Meta Description",
            "partial",
            "high",
            f"Meta description present ({len(meta)} chars) but outside ideal 50–160 char range.",
            weight,
            weight * 0.6,
        )
    else:
        add_signal(
            "Meta Description",
            "missing",
            "high",
            "No meta description. AI systems must guess a summary from body text, reducing citation accuracy.",
            weight,
            0,
        )

    # ── 3. H1 Heading ─────────────────────────────────────────────────
    headings = page_data.get("headings", [])
    weight = 10
    if headings:
        add_signal(
            "H1/H2 Heading Structure",
            "present",
            "high",
            f"{len(headings)} heading(s) detected. Headings create semantic structure that AI systems parse for entity understanding.",
            weight,
            weight,
        )
    else:
        add_signal(
            "H1/H2 Heading Structure",
            "missing",
            "high",
            "No headings found. AI systems rely on heading hierarchy to understand page sections and topics.",
            weight,
            0,
        )

    # ── 4. Image Presence ──────────────────────────────────────────────
    images = page_data.get("images", [])
    weight = 5
    if images:
        add_signal(
            "Images Detected",
            "present",
            "low",
            f"{len(images)} image(s) found. Visual content improves multimodal AI understanding.",
            weight,
            weight,
        )
    else:
        add_signal(
            "Images Detected",
            "missing",
            "low",
            "No images detected. Consider adding relevant images with descriptive alt text.",
            weight,
            0,
        )

    # ── 5. Existing JSON-LD ────────────────────────────────────────────
    existing = page_data.get("existing_schema", [])
    weight = 20
    if existing:
        types = [s.get("@type", "Unknown") for s in existing if isinstance(s, dict)]
        add_signal(
            "Existing Structured Data (JSON-LD)",
            "present",
            "high",
            f"JSON-LD already present: {', '.join(types)}. Strongly supports AI entity recognition.",
            weight,
            weight,
        )
    else:
        add_signal(
            "Existing Structured Data (JSON-LD)",
            "missing",
            "high",
            "No JSON-LD detected. This is the single highest-impact GEO fix: add the recommended schema below.",
            weight,
            0,
        )

    # ── 6. OG Tags ─────────────────────────────────────────────────────
    og = page_data.get("og_data", {})
    weight = 10
    if og.get("title") and og.get("description"):
        add_signal(
            "Open Graph Tags",
            "present",
            "medium",
            "OG title and description present. Improves how AI systems understand page identity when crawling social metadata.",
            weight,
            weight,
        )
    elif og:
        add_signal(
            "Open Graph Tags",
            "partial",
            "medium",
            f"Partial OG tags found ({', '.join(og.keys())}). Add og:title and og:description for full coverage.",
            weight,
            weight * 0.5,
        )
    else:
        add_signal(
            "Open Graph Tags",
            "missing",
            "medium",
            "No Open Graph tags detected. OG tags are crawled by many AI systems and news aggregators.",
            weight,
            0,
        )

    # ── 7. Description Quotability ─────────────────────────────────────
    weight = 10
    meta_text = meta or ""
    if len(meta_text) >= 80 and not meta_text.endswith("..."):
        add_signal(
            "Quotable Snippet Quality",
            "present",
            "medium",
            "Meta description reads as a complete sentence — ideal for AI answer extraction.",
            weight,
            weight,
        )
    elif meta_text:
        add_signal(
            "Quotable Snippet Quality",
            "partial",
            "medium",
            "Meta description exists but may be truncated or incomplete. Write it as a full standalone sentence.",
            weight,
            weight * 0.4,
        )
    else:
        add_signal(
            "Quotable Snippet Quality",
            "missing",
            "medium",
            "No quotable snippet available for AI engines to extract as an answer.",
            weight,
            0,
        )

    # ── 8. Page Type Clarity ───────────────────────────────────────────
    weight = 10
    page_type = page_data.get("page_type", "webpage")
    if page_type in ("article", "product", "organization"):
        add_signal(
            "Entity Type Clarity",
            "present",
            "medium",
            f"Page content signals a clear entity type: '{page_type}'. AI systems can confidently categorise this page.",
            weight,
            weight,
        )
    else:
        add_signal(
            "Entity Type Clarity",
            "partial",
            "medium",
            "Page type is ambiguous (detected as generic 'webpage'). Add structured content signals to clarify entity type.",
            weight,
            weight * 0.3,
        )

    # ── Score ──────────────────────────────────────────────────────────
    score = round((earned_weight / total_weight) * 100) if total_weight > 0 else 0

    # ── Recommendations ────────────────────────────────────────────────
    recommendations = _build_recommendations(signals, page_data, schema_block)

    return score, signals, recommendations


def _build_recommendations(
    signals: List[Dict],
    page_data: Dict,
    schema_block: Dict,
) -> List[str]:
    recs = []
    missing = {s["signal"] for s in signals if s["status"] in ("missing", "partial")}

    if "Existing Structured Data (JSON-LD)" in missing:
        schema_type = schema_block.get("@type", "WebPage")
        recs.append(
            f"[CRITICAL] Add the recommended {schema_type} JSON-LD block to your <head>. "
            "This is the single most impactful change for AI citation readiness."
        )

    if "Meta Description" in missing:
        recs.append(
            "[HIGH] Write a meta description of 50–160 characters as a complete, standalone sentence. "
            "AI systems extract this directly as an answer snippet."
        )

    if "Page Title" in missing:
        recs.append(
            "[HIGH] Add or shorten your <title> tag to 30–65 characters. "
            "Titles are the primary entity signal for AI answer engines."
        )

    if "Open Graph Tags" in missing:
        recs.append(
            "[MEDIUM] Add og:title, og:description, og:image, and og:type tags. "
            "These are consumed by social AI crawlers and LLM-based search tools."
        )

    if "H1/H2 Heading Structure" in missing:
        recs.append(
            "[MEDIUM] Use a clear H1→H2→H3 heading hierarchy. "
            "Heading structure is how AI systems parse document sections and extract sub-topics."
        )

    if "Quotable Snippet Quality" in missing:
        recs.append(
            "[MEDIUM] Rewrite your meta description as a factual, complete sentence without trailing ellipsis. "
            "AI systems prefer self-contained quotable text."
        )

    if "Entity Type Clarity" in missing:
        recs.append(
            "[LOW] Ensure your page content clearly signals its type. "
            "For articles, include author and date. For products, include price. For orgs, include contact info."
        )

    if "Images Detected" in missing:
        recs.append(
            "[LOW] Add at least one relevant image with a descriptive alt attribute. "
            "Images improve multimodal AI understanding and citation richness."
        )

    if not recs:
        recs.append(
            "Great GEO foundation! Consider adding FAQ schema or HowTo schema "
            "to capture additional AI answer surfaces."
        )

    return recs
