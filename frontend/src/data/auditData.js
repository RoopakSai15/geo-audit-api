// Sample GEO audit result for stripe.com/payments
// This represents what the POST /audit endpoint returns for a real company page.
// Stripe is chosen as it's a well-known B2B product page — the kind of page
// Villion's customers would audit most frequently.

const SAMPLE_AUDIT = {
  url: "https://stripe.com/payments",
  audited_at: "2025-01-15T09:32:11Z",
  page_title: "Payments | Stripe",
  meta_description:
    "Stripe's payments platform lets you accept credit cards, debit cards, and popular payment methods around the world for any type of business.",
  headings: [
    "A fully integrated suite of payments products",
    "Payments designed for developers, optimised for everyone",
    "Accept any payment method",
    "Conversion-optimised checkout",
    "Global payment infrastructure",
    "Built for platform businesses",
  ],
  images: [
    "https://images.ctfassets.net/fzn2n1nzq965/1234/payments-hero.png",
    "https://images.ctfassets.net/fzn2n1nzq965/5678/checkout-ui.png",
    "https://images.ctfassets.net/fzn2n1nzq965/9012/global-map.png",
  ],
  page_type: "product",
  geo_score: 61,
  geo_signals: [
    {
      signal: "Page Title",
      status: "partial",
      impact: "high",
      detail:
        "Title is only 18 chars — well below the ideal 30–65 range. 'Payments | Stripe' lacks entity context. Consider 'Stripe Payments — Accept Cards & Digital Wallets Globally'.",
    },
    {
      signal: "Meta Description",
      status: "present",
      impact: "high",
      detail:
        "153 chars, reads as a complete sentence. High probability of being extracted as an AI answer snippet for queries about online payment infrastructure.",
    },
    {
      signal: "H1/H2 Heading Structure",
      status: "present",
      impact: "high",
      detail:
        "6 headings detected across H1–H2. Clear semantic hierarchy helps AI systems decompose the page into sub-topics (checkout, global payments, platforms).",
    },
    {
      signal: "Images Detected",
      status: "present",
      impact: "low",
      detail:
        "3 images found. Stripe uses descriptive filenames (payments-hero, checkout-ui) but alt attributes could not be verified from static scraping.",
    },
    {
      signal: "Existing Structured Data (JSON-LD)",
      status: "missing",
      impact: "high",
      detail:
        "No JSON-LD detected. Despite Stripe's authority and rich content, the absence of Product schema means AI engines must infer entity identity from text alone — a significant citation risk.",
    },
    {
      signal: "Open Graph Tags",
      status: "present",
      impact: "medium",
      detail:
        "og:title, og:description, og:image all present. Stripe's OG setup is complete and well-formed, which benefits AI crawlers that consume social metadata.",
    },
    {
      signal: "Quotable Snippet Quality",
      status: "present",
      impact: "medium",
      detail:
        "Meta description reads as a self-contained factual statement — ideal for AI answer extraction. No trailing ellipsis, no promotional language.",
    },
    {
      signal: "Entity Type Clarity",
      status: "partial",
      impact: "medium",
      detail:
        "Strong product signals (pricing keywords, feature lists) but no explicit Product schema confirms this. AI engines may classify as a generic 'software' page rather than a 'Payment Processor' entity.",
    },
  ],
  recommended_schema: {
    "@context": "https://schema.org",
    "@type": "Product",
    name: "Stripe Payments",
    description:
      "Stripe's payments platform lets you accept credit cards, debit cards, and popular payment methods around the world for any type of business.",
    url: "https://stripe.com/payments",
    brand: {
      "@type": "Brand",
      name: "Stripe",
      url: "https://stripe.com",
      sameAs: [
        "https://www.wikidata.org/wiki/Q3323514",
        "https://en.wikipedia.org/wiki/Stripe,_Inc.",
        "https://www.linkedin.com/company/stripe",
      ],
    },
    offers: {
      "@type": "Offer",
      url: "https://stripe.com/payments",
      priceCurrency: "USD",
      price: "0.00",
      priceSpecification: {
        "@type": "UnitPriceSpecification",
        price: "2.9",
        priceCurrency: "USD",
        unitText: "% + $0.30 per transaction",
      },
      availability: "https://schema.org/InStock",
      seller: {
        "@type": "Organization",
        name: "Stripe, Inc.",
        url: "https://stripe.com",
      },
    },
    applicationCategory: "FinanceApplication",
    operatingSystem: "Web, iOS, Android",
    audience: {
      "@type": "Audience",
      audienceType: "Developers, Businesses",
    },
  },
  recommendations: [
    "[CRITICAL] Add the recommended Product JSON-LD block to <head>. Despite Stripe's domain authority, the absence of structured data means AI systems cannot confidently cite this page as a 'Payment Processor' entity.",
    "[HIGH] Expand the page title from 18 to 50+ characters. 'Stripe Payments — Accept Cards, Wallets & ACH Globally' gives AI engines richer entity context without sacrificing brevity.",
    "[MEDIUM] Add sameAs links to the Brand schema (Wikidata, Wikipedia, LinkedIn). Entity disambiguation via knowledge graph links is the strongest GEO signal for established companies.",
    "[MEDIUM] Confirm all 3 images have descriptive alt attributes. Alt text is processed by multimodal AI systems and contributes to image citation in AI search results.",
    "[LOW] Consider adding a FAQPage schema block drawn from Stripe's existing documentation links on this page. FAQ schema directly feeds Google AI Overviews and Perplexity answer boxes.",
  ],
};

export const ARCHITECTURE_NOTES = {
  decision1: {
    title: "Rule-based schema selection, not LLM",
    detail:
      "JSON-LD field population uses deterministic rules because fields must reflect actual page values. An LLM risks fabricating prices or author names. Rules give correctness guarantees with zero API cost.",
    alternative: "Could use an LLM to infer missing fields from body text (e.g. price extraction) — but only as a clearly-labelled 'best guess', never as authoritative schema.",
  },
  decision2: {
    title: "requests + BeautifulSoup over Playwright",
    detail:
      "Static HTML scraping covers ~85% of GEO audit targets (metadata, headings, OG tags) without browser overhead. Playwright adds 3–5s per page and requires a binary — unjustifiable for MVP.",
    alternative: "Playwright fallback for JS-rendered SPAs. Detect JS-heavy pages by comparing raw HTML content length vs. a headless render, and route accordingly.",
  },
  decision3: {
    title: "Weighted signal scoring over ML model",
    detail:
      "The 8-signal weighted checklist is auditable and trustworthy. A CTO can look at a score of 61 and immediately see which 3 signals dragged it down. An ML model would be a black box.",
    alternative: "Train a regression model on real citation data (which pages get cited by ChatGPT/Perplexity) to learn true signal weights. But this requires labelled data we don't have at MVP.",
  },
};

export default SAMPLE_AUDIT