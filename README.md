# GEO Audit API

## Mini GEO Audit API — Internship Submission

**Name:** Roopak  
**Role:** Junior Full-Stack AI Engineer — Villion  

## Stack
Python · FastAPI · BeautifulSoup4 · React  

## API Endpoint
`POST /audit`

## What this project does
You give it a URL and it tells you how well that page is set up to be cited by AI tools like ChatGPT or Perplexity. It checks things like the page title, meta description, headings, and whether there's any structured data (JSON-LD) on the page. Then it gives a score and recommendations on what to fix.

---

## 1. Setup Instructions

### Requirements
- Python 3.10+
- Node.js 18+ (for the React frontend)
- pip

### Running the API
```bash
git clone https://github.com/roopak/geo-audit-api.git
cd geo-audit-api/backend
pip install -r requirements.txt
uvicorn main:app --reload
```
The API will be running at:
http://localhost:8000

Docs available at:
http://localhost:8000/docs

### Running the React frontend

### Running the React frontend
```bash
cd geo-audit-ui
npm install
npm start
```

Opens at:
http://localhost:3000

The frontend shows a sample audit result for stripe.com/payments.

Testing the endpoint
```bash
curl -X POST http://localhost:8000/audit \
-H "Content-Type: application/json" \
-d '{"url": "https://example.com"}'
```

## 2. Architecture Overview

The backend is a FastAPI app split into modules. When you call the /audit endpoint, it runs three steps in order: scrape the page, generate a JSON-LD schema recommendation, then compute a GEO score.

### Files and Responsibilities
| File	                         | What it does                                                |
|          ------                |     ----------                                              |
| main.py                        |  Creates the FastAPI app and includes the router            |             
| routers/audit.py               |  Defines the POST /audit endpoint, handles errors           |   
| models/schemas.py	             |  Pydantic models for request and response validation        |   
| scraper.py                     |  Fetches the page and extracts title, headings, images etc. |          
| services/schema_recommender.py |  Generates the JSON-LD block based on page type             |
| services/geo_scorer.py         |  Scores the page on 8 GEO signals, builds recommendations   |

### Request Flow
1. Validate — Pydantic checks the URL is valid before anything else
2. Scrape — requests + BeautifulSoup fetch and parse the page HTML
3. Infer type — Keyword matching decides if it's an article, product, org, or generic page
4. Schema — Deterministic rules build the right JSON-LD block for that page type
5. Score — 8 signals are checked and weighted to produce a 0–100 score
6. Respond — Everything is returned as a validated JSON response

## 3. Design Decision Log

This section explains the main choices I made and why. I tried to think about when to use simple rules vs when to actually use an LLM.

### Why requests + BeautifulSoup instead of Playwright

I started by thinking about Playwright (headless browser) because it can handle JavaScript-rendered pages. But most of the pages a GEO tool would audit — marketing pages, blog posts, product pages — have their title, meta description, and headings in the raw HTML.

Playwright adds a lot of overhead (it needs a browser binary, takes 3–5 seconds per page) for something that isn't needed most of the time.

So I went with requests + BeautifulSoup for the MVP. If JS-rendering becomes necessary, Playwright would be a logical next step.

### Why I used rules for schema generation instead of an LLM

My first instinct was to ask an LLM to generate the JSON-LD block. But JSON-LD is supposed to describe real things on the page — the actual title, the real price, the correct author.

If an LLM generates these fields, it might make things up. A rule that says "take the title tag value and put it in the headline field" is always going to be more accurate than a language model guessing.

So rules made more sense here.

### Where an LLM would actually help

There are a few places where I think an LLM would genuinely be useful:

1. Writing a meta description when the page doesn't have one
2. Detecting FAQ-style content and generating FAQPage schema
3. Writing more specific recommendations

These are marked in the code as "LLM enhancement points".

### Why the score is a weighted checklist and not a model

I considered making the GEO score smarter — like a trained model based on which pages get cited by AI tools.

But:

- I don’t have that training data
- A black-box score is hard to explain

A checklist is more transparent. If a page scores 61, you can clearly see what failed (e.g., missing JSON-LD).

### Biggest limitation

The scraper doesn't handle JavaScript-rendered pages well.

Modern sites (React, Next.js) often load content after JS runs, so the scraper may get near-empty HTML.

Fix: Add Playwright as a fallback when HTML is too small.
I skipped it here to keep things simple, but it’s the first improvement I’d add.


---