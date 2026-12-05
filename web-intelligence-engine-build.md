# Web Intelligence Engine: Search, Crawl, Index and Marketing Analytics

Version 1.0 · Prepared 2026-12-04 · Purpose: a self-hosted system that searches the web through licensed APIs, crawls chosen sites politely, indexes what it collects, and answers questions with cited sources for content, digital marketing and research work.

---

## 0. Status legend and an honest scope statement

| Tag | Meaning |
|---|---|
| ✅ **Primary** | Read from the provider's own page or terms. |
| 🟡 **Secondary** | From a third-party guide. Use for direction only. |
| ⚠️ **Verify** | Claimed, not confirmed. Do not build a dependency on it until confirmed. |

**Scope statement.** A global, Google-scale index of the whole web needs thousands of machines and billions of dollars. A small team cannot build that. This build file instead creates three things that together behave like a large search engine for your purposes:

1. **Federated search:** it asks licensed search APIs and your own index at the same time and merges the results.
2. **A curated index:** it crawls the domains you choose (client sites, competitors, industry sources, news) politely and keeps them searchable.
3. **Marketing intelligence:** it tracks rankings, content gaps, trends and competitor moves, and answers questions with cited sources.

Any document that promises "the whole web" in a small system is overselling. Set the expectation with clients in those terms.

---

## Part A: Research

### A1. Search access options (decision table)

| Option | What it gives | Cost and limits | Status | Decision |
|---|---|---|---|---|
| **Brave Search API** | Web results via a documented API | ✅ Prepaid credits. $5 free credit each month. Search plan $5 per 1,000 requests, 50 requests per second. Answers plan also available. No fixed monthly quota listed. | ✅ | **Primary provider** |
| **Google Custom Search JSON API** | Google results via a custom search engine | ✅ Closed to new customers. Ends **1 January 2027**. | ✅ | **Do not build on it.** Plan migration if you already use it. |
| **Google's partner-only full web search** | Full web results | ✅ Available by contacting Google through a form; partner-only. | ✅ | Investigate if the budget allows; not a planning assumption |
| **Vertex AI Search** (Google) | Search over up to 50 domains you specify | ✅ Named by Google as an alternative for limited domain sets | ✅ | Option for a curated index with Google-quality retrieval; check pricing |
| **SearXNG (self-hosted metasearch)** | Aggregates results from several upstream engines | 🟡 Open-source, self-hosted. Results depend on upstream engines' terms. | 🟡 | Use for internal experiments; check each upstream engine's terms before any client use |
| **Scraping search result pages** | Raw results | ⚠️ Most engines prohibit automated querying in their terms. Risk of blocks and legal claims. | ⚠️ | **Do not use** for production |

**Key finding:** the most affordable and clearly licensed route to live web search is a paid API (Brave) plus your own curated index. Building on Google's custom search endpoint is no longer viable after 2027.

### A2. Crawling: the legal and technical rules

**Robots Exclusion Protocol (RFC 9309, ✅ primary, IETF standard).** It defines how crawlers read `robots.txt`: fetch it first, obey the rules for your user agent, and treat errors with caution. Google documents how it interprets the specification (✅ primary).

**What a compliant crawler must do:**

1. Identify itself with a user-agent string that names the product and gives a contact URL or email.
2. Fetch `robots.txt` before crawling a host, cache it, and obey `Disallow` and `Crawl-delay` where present.
3. Rate-limit per host (for example, one request per 2–5 seconds unless the site agrees otherwise).
4. Honour `noindex` and similar directives, and do not index pages behind logins or paywalls.
5. Do not bypass CAPTCHAs, authentication, paywalls or access controls.
6. Keep a do-not-crawl list and act on removal requests quickly.
7. Store only what you need; drop personal data you do not need.

**⚠️ Not a substitute for legal advice.** Whether crawling and storing a page is lawful depends on the country, the site's terms and the content type. Use the rules above as the engineering baseline and get legal review before commercial use.

### A3. Corpus option: Common Crawl (✅ primary, terms of use last updated 7 March 2024)

Common Crawl publishes large public web archives. Its terms set the following:

- **Licence:** limited, non-exclusive, non-transferable. Use must be lawful.
- **Stated purpose:** innovation, education and research.
- **No attribution requirement** in the terms.
- **Crawled content belongs to its original source.** Common Crawl does not guarantee accuracy or lawfulness. Users must respect third-party copyright and other rights.
- **Personal information:** you may not harvest personal information for use separately from the crawled content, and you may not invade privacy.
- **Indemnity:** you must indemnify Common Crawl against third-party claims arising from your use, including AI use and generated content.
- **Liability cap:** Common Crawl's total liability is capped at USD 100.
- **Common Crawl itself recommends legal counsel** before any use, including commercial use.

**Planning implication:** use Common Crawl for research, benchmarking and discovery of domains. For client-facing commercial output, verify the relevant copyright and data rules with counsel, and do not republish crawled text.

### A4. Browsing and rendering

- Many modern sites load content with JavaScript. Use a headless browser only where needed, and only on pages you are allowed to crawl.
- Headless browsers use more memory and time. Use them as a fallback, not the default.
- 🟡 Third-party guides describe Playwright as a common choice; confirm the current licence and browser support before adopting.

### A5. Answers with citations

- Any answer generated from retrieved content must cite the source URLs and retrieval dates.
- Limit quoted text. Summarise in your own words. Do not reproduce long passages from copyrighted pages.
- Show the user when a result comes from a licensed API versus your own crawl.

### A6. Costs (planning figures)

| Item | Planning figure | Basis |
|---|---|---|
| Brave Search API queries | About USD 5 per 1,000 Search requests | ✅ Brave pricing page; check for changes |
| Brave monthly free credit | USD 5 per month per plan | ✅ Brave pricing page |
| Server (small VPS) | Varies by provider; check current plans | Market price; verify before budgeting |
| Local LLM | Electricity and hardware | Depends on hardware |
| Storage | Index size × overhead; plan for 3× raw text | Engineering estimate |

**Worked example (planning only):** 20,000 Brave Search requests per month costs about USD 100 (20 × USD 5), before any credit. Check the current price before committing.

---

## Part B: Build file

### B0. Goals and non-goals

**Goals**

- One query box that searches licensed web APIs and your curated index together.
- A crawler that is polite, auditable and limited to domains you approve.
- An index with hybrid search (keyword plus semantic) and citations.
- Marketing modules: SERP tracking, competitor monitoring, content gaps, trend watch.
- Every result shows where it came from and when.

**Non-goals**

- A global web index.
- Scraping search engine result pages in production.
- Bypassing logins, paywalls, CAPTCHAs or access controls.
- Republishing copyrighted content in bulk.
- Collecting personal data for profiling individuals.

### B1. Architecture

```
                ┌────────────────────────────── Query UI / API ──────────────────────────────┐
                │                                                                            │
                ▼                                                                            │
   ┌─────────────────────────┐                                                               │
   │ Query router            │  ◀─ rules: which sources, budget, locale, freshness           │
   └──┬───────────┬──────────┘                                                               │
      │           │                                                                          │
      ▼           ▼                                                                          │
 ┌──────────┐ ┌──────────────────┐  ┌──────────────────────┐                                  │
 │ Licensed │ │ Own index        │  │ Live fetch (limited) │                                  │
 │ APIs     │ │ (curated crawl)  │  │ allow-listed URLs    │                                  │
 │ Brave,   │ │ BM25 + vectors   │  │ robots-checked       │                                  │
 │ others   │ └────────┬─────────┘  └──────────┬───────────┘                                  │
 └────┬─────┘          │                       │                                              │
      └────────────────┼───────────────────────┘                                              │
                       ▼                                                                      │
              ┌──────────────────┐                                                            │
              │ Merge & dedupe   │  canonical URL, content hash                               │
              │ Rerank           │  hybrid score + source trust                               │
              └────────┬─────────┘                                                            │
                       ▼                                                                      │
              ┌──────────────────┐        ┌────────────────────────────┐                      │
              │ Answer (optional)│───────▶│ Local LLM (Ollama)         │                      │
              │ with citations   │        │ summarise, cite, no invent │                      │
              └────────┬─────────┘        └────────────────────────────┘                      │
                       ▼                                                                      │
                 Results + citations + provenance ─────────────────────────────────────────────┘

 Background jobs:
   Crawler (robots-aware, rate-limited) → Parser → Dedupe → Index writer → Index (OpenSearch or Meilisearch)
   Marketing jobs: SERP tracking, competitor watch, trend and gap analysis → Analytics DB → Dashboard
```

**Plain-English version.** A question goes to three places at once: licensed search providers, your own curated index, and (rarely, for specific URLs you approve) a live fetch. The answers are merged, de-duplicated and ranked. An optional local model writes a short answer that cites the sources. Behind the scenes, a polite crawler keeps your index fresh for the sites you have approved.

### B2. Phased scope

| Phase | Scope | Gate |
|---|---|---|
| 1 | Query router + Brave API adapter + result merge + provenance | Queries return merged results with source tags |
| 2 | Curated crawler (robots-aware, rate-limited) + parser + index for 50 approved domains | Crawl report shows zero robots violations; index search returns relevant pages |
| 3 | Hybrid ranking (keyword + embeddings) + evaluation set | Beats keyword-only on the labelled test set |
| 4 | Answers with citations (local LLM) + quote limits | Every answer cites sources; citation check passes |
| 5 | Marketing modules: SERP tracking, competitor watch, content gaps, trends | Weekly reports generated for two clients |
| 6 | Governance: takedown, do-not-crawl, audit log, privacy review | Legal review complete for target markets |

### B3. Repository layout

```
web-intel-engine/
├── README.md
├── pyproject.toml
├── .env.example
├── config/
│   ├── sources.yaml          # licensed APIs and their limits
│   ├── domains.yaml          # approved crawl domains and rules
│   ├── crawl.yaml            # user agent, rate limits, depth, freshness
│   └── ranking.yaml          # weights for hybrid ranking
├── engine/
│   ├── router.py             # decides which sources to query
│   ├── adapters/
│   │   ├── brave.py          # licensed search API
│   │   └── base.py           # adapter interface
│   ├── crawler/
│   │   ├── robots.py         # robots.txt fetch, cache, check
│   │   ├── fetcher.py        # polite HTTP client, rate limits
│   │   ├── parser.py         # extract text, title, canonical, dates
│   │   └── scheduler.py      # frequency per domain
│   ├── index/
│   │   ├── writer.py         # index writes and dedupe
│   │   ├── search.py         # keyword + vector search
│   │   └── schema.py         # index mappings
│   ├── rank.py               # merge, dedupe, rerank
│   ├── answer.py             # cited answers via local LLM
│   └── provenance.py         # source, time, licence tags
├── marketing/
│   ├── serp_tracker.py       # keyword positions from licensed APIs
│   ├── competitor_watch.py   # new pages and changes on approved domains
│   ├── content_gaps.py       # topics competitors cover and you do not
│   └── trends.py             # topic momentum from approved sources
├── api/
│   └── server.py             # /search, /answer, /source, /takedown
├── governance/
│   ├── do_not_crawl.txt
│   ├── takedown_log.md
│   └── audit.py              # append-only audit log
├── eval/
│   ├── judgments.csv         # human relevance labels
│   └── run_eval.py
└── docs/
    ├── licences.md
    ├── legal-review.md
    └── decisions.md
```

### B4. Configuration

**`config/sources.yaml`**

```yaml
# Licensed search sources. Check each provider's current terms and limits.
sources:
  brave:
    enabled: true
    endpoint: https://api.search.brave.com/res/v1/web/search   # verify before use
    api_key_env: BRAVE_API_KEY
    max_requests_per_second: 20        # below provider capacity for safety
    monthly_budget_usd: 100            # hard cap; the router stops calls past it
    cache_ttl_hours: 24
  own_index:
    enabled: true
  live_fetch:
    enabled: true
    allow_list_only: true              # only URLs from domains.yaml
```

**`config/domains.yaml`**

```yaml
# Curated crawl list. Add a domain only after a written approval.
domains:
  - host: example-client.com
    approved_by: "account lead, 2026-12-01"
    purpose: "client site index"
    max_pages: 2000
    max_depth: 4
    refresh_hours: 168
    include_paths: ["/blog/", "/services/"]
    exclude_paths: ["/account/", "/checkout/", "/search?"]
  - host: news.example-industry.org
    approved_by: "strategist, 2026-12-01"
    purpose: "industry news monitoring"
    max_pages: 500
    max_depth: 2
    refresh_hours: 24
```

**`config/crawl.yaml`**

```yaml
user_agent: "WebIntelBot/1.0 (+https://example-agency.com/bot; bot@example-agency.com)"
default_delay_seconds: 3          # per host, minimum between requests
respect_crawl_delay: true         # use robots.txt Crawl-delay when present
max_concurrent_hosts: 10
max_response_bytes: 2000000       # skip very large responses
timeout_seconds: 15
retry_attempts: 2
honour_noindex: true
follow_redirects_max: 3
robots_cache_hours: 24
store_raw_html: false             # store extracted text only, by default
store_text_days: 365
```

**`config/ranking.yaml`**

```yaml
hybrid:
  keyword_weight: 0.6
  vector_weight: 0.4
source_trust:       # starting values; tune on the eval set
  own_index_approved_domain: 1.0
  licensed_api: 0.9
  live_fetch: 0.8
freshness_half_life_days: 30
dedupe_on: [canonical_url, content_hash]
```

### B5. Data model

| Table or index | Key fields | Notes |
|---|---|---|
| `documents` | id, url, canonical_url, host, title, text, published_at, fetched_at, content_hash, lang, licence_note | Text only by default |
| `document_versions` | doc_id, fetched_at, content_hash | Track changes for competitor watch |
| `vectors` | doc_id, chunk_id, embedding, model_name | Store the model name for re-embedding later |
| `queries` | id, ts, text, router_plan, cost_usd, user_id | No personal data beyond what the user chooses to store |
| `results` | query_id, rank, source, url, score, provenance_json | Provenance is required on every row |
| `serp_observations` | keyword, engine, location, date, position, url | Only from licensed sources |
| `competitor_events` | domain, url, type (new, changed, removed), ts | From the crawler |
| `takedowns` | id, url, requested_by, received_at, actioned_at, reason | Required for removals |
| `audit_log` | ts, actor, action, target, detail_json | Append-only |

**Retention:** raw query logs 30 days; document text per `store_text_days`; audit log 3 years or as required.

### B6. Crawler specification (what the code must enforce)

**Checks before every request:**

1. Host is in `domains.yaml` and not in `governance/do_not_crawl.txt`.
2. `robots.txt` has been fetched within `robots_cache_hours` and allows this path for this user agent.
3. Per-host delay has elapsed (use `Crawl-delay` if present and larger).
4. Path matches include rules and does not match exclude rules.
5. Page count and depth limits for the domain have not been reached.

**After every response:**

1. Respect `noindex` (meta robots and `X-Robots-Tag`). Do not store the page.
2. Skip responses over `max_response_bytes` or with non-text content types.
3. Extract text, title, canonical URL and published date.
4. Compute `content_hash`; if unchanged, do not reindex.
5. Log the fetch to the audit log.

**Failure handling:** on 429 or 503, back off (double the delay, capped) and retry later. On 401 or 403 or a login wall, stop and mark the URL as not crawlable. Never try a workaround.

### B7. Code skeleton: polite fetch and robots check

```python
# engine/crawler/robots.py
from __future__ import annotations
import time
import urllib.parse
import urllib.robotparser
import urllib.request
from dataclasses import dataclass

@dataclass
class RobotsEntry:
    parser: urllib.robotparser.RobotFileParser
    fetched_at: float
    crawl_delay: float | None

class RobotsCache:
    def __init__(self, user_agent: str, ttl_seconds: int = 86400, timeout: int = 10):
        self.user_agent = user_agent
        self.ttl = ttl_seconds
        self.timeout = timeout
        self._cache: dict[str, RobotsEntry] = {}

    def _robots_url(self, url: str) -> str:
        parts = urllib.parse.urlsplit(url)
        return f"{parts.scheme}://{parts.netloc}/robots.txt"

    def _load(self, host_url: str) -> RobotsEntry:
        rp = urllib.robotparser.RobotFileParser()
        robots_url = self._robots_url(host_url)
        try:
            req = urllib.request.Request(robots_url, headers={"User-Agent": self.user_agent})
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                body = resp.read().decode("utf-8", errors="replace")
            rp.parse(body.splitlines())
        except Exception:
            # Conservative: if robots.txt cannot be read, disallow everything for now.
            rp.parse(["User-agent: *", "Disallow: /"])
        delay = rp.crawl_delay(self.user_agent)
        return RobotsEntry(parser=rp, fetched_at=time.time(), crawl_delay=delay)

    def entry(self, url: str) -> RobotsEntry:
        key = urllib.parse.urlsplit(url).netloc
        cached = self._cache.get(key)
        if cached is None or time.time() - cached.fetched_at > self.ttl:
            cached = self._load(url)
            self._cache[key] = cached
        return cached

    def allowed(self, url: str) -> bool:
        return self.entry(url).parser.can_fetch(self.user_agent, url)

    def crawl_delay(self, url: str) -> float | None:
        return self.entry(url).crawl_delay
```

```python
# engine/crawler/fetcher.py
import time
import urllib.parse
import urllib.request
from .robots import RobotsCache

class PoliteFetcher:
    def __init__(self, user_agent: str, default_delay: float = 3.0, max_bytes: int = 2_000_000):
        self.user_agent = user_agent
        self.default_delay = default_delay
        self.max_bytes = max_bytes
        self.robots = RobotsCache(user_agent)
        self._last_hit: dict[str, float] = {}

    def _wait(self, url: str) -> None:
        host = urllib.parse.urlsplit(url).netloc
        delay = max(self.default_delay, self.robots.crawl_delay(url) or 0.0)
        last = self._last_hit.get(host, 0.0)
        remaining = delay - (time.time() - last)
        if remaining > 0:
            time.sleep(remaining)
        self._last_hit[host] = time.time()

    def fetch(self, url: str) -> tuple[int, str, bytes] | None:
        """Return (status, content_type, body) or None if blocked by policy."""
        if not self.robots.allowed(url):
            return None                                   # robots.txt disallows this path
        self._wait(url)
        req = urllib.request.Request(url, headers={"User-Agent": self.user_agent})
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                ctype = resp.headers.get("Content-Type", "")
                if "text/html" not in ctype and "text/plain" not in ctype:
                    return None
                body = resp.read(self.max_bytes + 1)
                if len(body) > self.max_bytes:
                    return None
                return resp.status, ctype, body
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):                      # login or access wall: stop, do not work around
                return None
            raise
```

**Notes on this skeleton.** It is a starting point, not production code. It does not yet handle 429 backoff, `noindex` directives, retries or logging. Add them before any real crawl. The conservative rule (disallow everything if `robots.txt` cannot be read) is deliberate.

### B8. Code skeleton: router, merge and hybrid ranking

```python
# engine/rank.py
from __future__ import annotations
from dataclasses import dataclass, field
import hashlib
import math
import time

@dataclass
class Hit:
    url: str
    canonical_url: str | None
    title: str
    snippet: str
    source: str                 # "brave" | "own_index" | "live_fetch"
    keyword_score: float = 0.0  # normalised 0..1
    vector_score: float = 0.0   # normalised 0..1
    published_ts: float | None = None
    content_hash: str | None = None
    extra: dict = field(default_factory=dict)

def dedupe(hits: list[Hit]) -> list[Hit]:
    seen_urls: set[str] = set()
    seen_hashes: set[str] = set()
    out: list[Hit] = []
    for h in hits:
        key = h.canonical_url or h.url
        if key in seen_urls:
            continue
        if h.content_hash and h.content_hash in seen_hashes:
            continue
        seen_urls.add(key)
        if h.content_hash:
            seen_hashes.add(h.content_hash)
        out.append(h)
    return out

def freshness(published_ts: float | None, half_life_days: float = 30.0) -> float:
    if published_ts is None:
        return 0.5                       # unknown date: neutral
    age_days = max(0.0, (time.time() - published_ts) / 86400.0)
    return 0.5 ** (age_days / half_life_days)

SOURCE_TRUST = {"own_index": 1.0, "brave": 0.9, "live_fetch": 0.8}

def hybrid_rank(
    hits: list[Hit],
    keyword_weight: float = 0.6,
    vector_weight: float = 0.4,
    half_life_days: float = 30.0,
) -> list[Hit]:
    scored = []
    for h in hits:
        base = keyword_weight * h.keyword_score + vector_weight * h.vector_score
        trust = SOURCE_TRUST.get(h.source, 0.5)
        fresh = 0.7 + 0.3 * freshness(h.published_ts, half_life_days)   # freshness nudges, never dominates
        h.extra["final"] = base * trust * fresh
        scored.append(h)
    return sorted(scored, key=lambda x: x.extra["final"], reverse=True)

def make_provenance(h: Hit) -> dict:
    return {
        "source": h.source,
        "url": h.url,
        "canonical_url": h.canonical_url,
        "retrieved_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "content_hash": h.content_hash,
    }
```

**Why hybrid.** Keyword search finds exact terms; vector search finds meaning. Using both, with weights tuned on a labelled set (Section B11), beats either alone for most content queries. The weights above are starting values, not findings.

### B9. Answer generation with citations (rules)

1. Retrieve first. Generate only from retrieved text.
2. Every sentence that states a fact must cite at least one source URL.
3. If sources disagree, say so and show both.
4. If nothing relevant is retrieved, say so. Do not fill the gap from model memory.
5. Quote at most a short phrase; paraphrase the rest.
6. Show retrieval dates. Mark any answer older than the freshness threshold for the topic.
7. Show the user the source list separately, not only inline links.

**Prompt template (for the local model):**

```
You answer using only the sources provided.
Rules: cite [n] for every factual sentence. If the sources do not answer the question,
say "The sources do not answer this." Do not add facts from memory. Keep quotes under 15 words.
Sources:
[1] {title} | {url} | retrieved {date}
{text excerpt}
...
Question: {question}
```

### B10. API

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/search?q=...&locale=...&fresh_days=...` | Merged results with provenance |
| `POST` | `/answer` | Cited answer built from retrieved sources |
| `GET` | `/source/{doc_id}` | Document text, provenance and version history |
| `POST` | `/takedown` | Remove a URL from the index and log the request |
| `GET` | `/marketing/serp?keyword=...&location=...` | SERP positions from licensed sources |
| `GET` | `/marketing/competitors/{domain}` | Recent new, changed or removed pages |
| `GET` | `/marketing/gaps?client=...` | Topics competitors cover and the client does not |

Auth: per-user API token; per-user rate limits; the budget cap in `sources.yaml` enforced server-side.

### B11. Evaluation

**Labelled set.** Build 150–300 queries with human-judged relevance (0 = irrelevant, 1 = partly, 2 = relevant, 3 = ideal). Include real client questions, not only synthetic ones.

**Metrics:**

| Metric | Target to start |
|---|---|
| NDCG@10 | Hybrid beats keyword-only by at least 5% |
| Citation accuracy (sampled answers) | ≥ 95% of cited claims supported by the cited source |
| Unsupported-claim rate in answers | ≤ 2% in sampled review |
| Robots violations in crawl logs | 0 |
| Takedown turnaround | ≤ 2 working days |
| Cost per 1,000 queries | Within the budget in `sources.yaml` |

**Review cadence:** each month, re-judge 30 random queries and 30 random answers.

### B12. Governance

**Approvals.** A domain goes into `domains.yaml` only after a written approval by the account lead, with the purpose and limits recorded.

**Takedowns.** Publish a contact address on the bot page. On a valid request: remove the URL from the index within two working days, log it in `takedowns`, and confirm to the requester. Keep the request for the legal retention period.

**Do-not-crawl.** Maintain `governance/do_not_crawl.txt`. Check it before every fetch.

**Copyright.** Store extracted text only by default. Do not republish full copyrighted text. Show snippets and links. Get legal advice before any commercial redistribution of text.

**Personal data.** The engine should not build profiles of named individuals. Exclude pages whose main purpose is personal information about private people (for example, directories of private addresses). Apply data-minimisation and retention rules. Kenya's Data Protection Act (2019) and any applicable foreign laws apply to personal data; confirm obligations with a qualified adviser. This document is not legal advice.

**Security.** Keep the search API keys in a secrets manager or `.env` outside version control. Restrict the API to authenticated users. Log every query and every fetch.

**Transparency to users.** Every result shows its source and retrieval date. Answers say when they are generated and that they are based on listed sources.

### B13. Deployment (sketch)

```yaml
# docker-compose.yml (sketch; verify images and versions before use)
services:
  api:
    build: .
    command: uvicorn api.server:app --host 0.0.0.0 --port 8000
    env_file: .env
    ports: ["127.0.0.1:8000:8000"]
    depends_on: [index]
    restart: unless-stopped
  crawler:
    build: .
    command: python -m engine.crawler.scheduler
    env_file: .env
    volumes: ["./config:/app/config:ro", "./data:/app/data"]
    restart: unless-stopped
  index:
    image: getmeili/meilisearch:latest        # 🔎 verify tag and licence for your use
    environment:
      - MEILI_MASTER_KEY=${MEILI_MASTER_KEY}
    volumes: ["./data/meili:/meili_data"]
    # no published ports; the API reaches it on the internal network
  llm:
    image: ollama/ollama:latest
    volumes: ["./data/ollama:/root/.ollama"]
    # no published ports
```

**Choice of index.** Meilisearch is simple and fast for keyword search and supports vector search in recent versions (🔎 verify). OpenSearch is heavier but mature for large corpora. Start with one; move only if volume demands it.

### B14. Cost model (planning)

| Line | Basis | Planning estimate |
|---|---|---|
| Brave Search requests | Requests × price per 1,000 (USD 5) | 20,000 requests/month ≈ USD 100 (before the USD 5 monthly credit) |
| Server | Provider plan | Check current pricing |
| Local LLM | Hardware and power | Depends on hardware |
| Storage | Text volume × 3 | Estimate from corpus size |
| Legal review | One-off plus annual | Budget separately |

Set `monthly_budget_usd` in `sources.yaml` so the router stops licensed calls when the cap is reached. Cache results (`cache_ttl_hours`) to cut repeat costs.

### B15. Test plan

- **Robots:** a test site with a disallowed path; the fetcher must never request it.
- **Rate:** 100 simulated requests to one host; the gap between requests must match the configured delay.
- **Auth wall:** a 401 or 403 response must stop the URL and never retry with another method.
- **Dedupe:** two URLs with the same canonical URL or content hash return one result.
- **Provenance:** every result row contains source, URL, timestamp and hash.
- **Citations:** a sampled answer where a cited source is removed must fail the citation check.
- **Takedown:** a removed URL must not appear in search after the takedown is processed.
- **Budget:** when the monthly cap is reached, licensed calls stop and the user sees a clear message.

### B16. Build plan (12 weeks, small team)

| Week | Milestone | Gate |
|---|---|---|
| 1–2 | Repo, config, Brave adapter, router, provenance | Merged results with source tags |
| 3–4 | Robots cache, polite fetcher, parser, 10 test domains | Robots test and rate test pass |
| 5–6 | Index writer, keyword search, dedupe, scheduler | 50 approved domains indexed |
| 7–8 | Vector index, hybrid ranking, labelled eval set | Hybrid beats keyword on the eval set |
| 9 | Cited answers, citation check | Citation test passes on sampled answers |
| 10 | Marketing modules: SERP tracking, competitor watch | Weekly report for two clients |
| 11 | Governance: takedown, do-not-crawl, audit log, legal review | Legal review complete for target markets |
| 12 | Hardening, load test, documentation | Runbook complete; budget cap verified |

### B17. Go-live checklist

- [ ] Every licensed source's terms and limits recorded in `docs/licences.md`.
- [ ] Legal review done for each target market and for AI use of crawled text.
- [ ] Every crawled domain has a written approval in `domains.yaml`.
- [ ] Robots, rate-limit, noindex and auth-wall tests pass.
- [ ] Takedown process published and tested.
- [ ] Budget cap set and enforced.
- [ ] Citation check passes on the evaluation set.
- [ ] Audit log writes every query, fetch and takedown.
- [ ] No scraping of search result pages in production.
- [ ] Clients have been told what the index covers and what it does not.

---

## Part C: Sources

**Primary (✅):**
- Google, Custom Search JSON API overview (closed to new customers; ends 1 January 2027): https://developers.google.com/custom-search/v1/overview
- Brave Search API pricing and plans: https://api-dashboard.search.brave.com/documentation/pricing
- Common Crawl, Terms of Use (last updated 7 March 2024): https://commoncrawl.org/terms-of-use
- IETF RFC 9309, Robots Exclusion Protocol: https://rfc-editor.org/rfc/rfc9309
- Google, How Google interprets the robots.txt specification: https://developers.google.com/search/reference/robots_txt

**Secondary (🟡), search results only, not read in full:**
- SearXNG project documentation and comparison pages (for self-hosted metasearch).
- Third-party analyses of Google's custom search shutdown and alternatives.

**Verify before use (⚠️):**
- Any claim about the index size, freshness or accuracy of third-party search APIs.
- Current availability and terms of Google's partner-only full-web search.

---

## Part D: Summary

- A small team can build a credible, large-feeling search and research engine by **federating licensed APIs with a curated index**, not by crawling the whole web.
- **Do not build on Google's Custom Search JSON API**: it is closed to new customers and ends on 1 January 2027.
- **Brave Search API** is the clearest current route to live web results, at roughly USD 5 per 1,000 Search requests with a USD 5 monthly credit (check current pricing).
- A **polite crawler** follows RFC 9309, rate limits, honours noindex, stops at login and paywall walls, and keeps a takedown process.
- **Common Crawl** is useful for research and discovery. Its terms place copyright and indemnity duties on you and recommend legal counsel for commercial use.
- Every answer must **cite its sources** and say when they were retrieved. Never let the model answer from memory.
- Scraping search result pages is off the table for production; it breaks terms and invites blocks.
