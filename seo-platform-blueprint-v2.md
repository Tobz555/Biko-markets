# Zero-Cost Self-Hosted SEO Platform: Expanded and Corrected Blueprint (v2)

Version 2.0 · Prepared 2026-12-04 · Based on the v1 blueprint, expanded, corrected and tightened.

---

## 0. How to read this document

Every component is labelled with a **status tag** so you know how much to trust each claim:

| Tag | Meaning |
|---|---|
| ✅ **Verified-in-design** | Standard, well-understood pattern (Docker, SQLite, REST, nginx). Safe to build on. |
| 🔎 **Verify-before-deploy** | A specific product, image name, port, feature count or price taken from the v1 source. Confirm it on the project's own repo or docs before you rely on it. |
| ⚠️ **Policy risk** | Technically possible but can get a site penalised or breach a terms of service. Read Section 11 first. |

The v1 blueprint gave specific numbers (96 tools, 45+ signals, 106 checks, $2 credit ≈ 4,000 calls, image names). These are vendor claims and were **not independently checked** when this document was written. They are kept, but tagged 🔎.

---

## 1. What changed from v1

**Corrections**

1. **"No paid APIs" was overstated.** Several sidecars depend on API keys, free tiers or credits (Brave, SpecStream, optional LLM keys). The platform can run without them, but some features degrade. The table in Section 5.2 shows exactly what each feature falls back to.
2. **"Zero cost" means zero *licence* cost.** Real costs remain: a VPS (or free tier with limits), electricity for local LLMs, a domain, and any API you choose to add later.
3. **Compose file exposed every service on a public port.** Only the core dashboard and an optional reverse proxy should be reachable. Internal services now sit on a private Docker network.
4. **Hardware minimum was inconsistent.** A 4 GB box cannot run the core, several sidecars and a 7B model at once. Section 9 gives tiered sizing.
5. **Integration protocols contradicted each other.** Scribae appeared as both a CLI and an MCP server. Section 6 now lists one primary interface per tool, with the alternate marked.
6. **Schema generator promised FAQ and HowTo rich results.** Google has restricted these rich results in recent years. Section 5.4 now states what to expect and treats them as markup hygiene, not a ranking lever.
7. **Programmatic local pages and spintax were presented as features.** Both carry a spam-policy risk when used thinly. They now have guardrails (Section 11).
8. **AI visibility tracking presented as a clean zero-cost feature.** Measuring third-party AI answers reliably usually needs either a paid API or scraping a public interface. Section 5.7 spells out the trade-off.
9. **Duplicate and inconsistent steps.** The audit workflow listed the core crawler and CrawlObserver as two separate baseline crawls. They are now one crawl with a deep mode.
10. **Garbled rows** in the limitations table ("Visual SEO Studio … folds visualisation") are rewritten.

**Expansions**

- Plain-English explanations and diagrams for every major part (for visual learners).
- Data model, security model, compliance section, quality gates per phase, maintenance policy, go-live checklist, glossary.
- A corrected, hardened `docker-compose.yml` with profiles, healthchecks, restart policies and log limits.
- A `.env` template and backup/restore procedure.

---

## 2. The platform in plain English

Think of the platform as a **workshop with one front desk**.

- The **front desk** is the core dashboard (All-In-One Free SEO Tool). You talk to it. It keeps the master record of clients, sites, keywords, audits and reports.
- The **workshop tools** are specialist sidecars. Each does one job well: crawling pages, checking search results, validating schema, scoring content, watching AI answers, and so on.
- The **assistant** is a local language model (via Ollama). It drafts and summarises, but it never talks to the outside web on its own.
- The **storage room** is a single SQLite file (plus per-tool databases) on your server. Nothing leaves it except the requests you make to public websites and search engines.

```
  YOU
   │  (browser, over HTTPS via reverse proxy)
   ▼
┌───────────────────────────────────────────────┐
│  FRONT DESK: Core dashboard  (SQLite)         │
│  clients · sites · keywords · audits · reports│
└───────┬───────────────────────────────────────┘
        │  asks the workshop tools for work
        ▼
┌───────────────────────────────────────────────────────────────┐
│ Crawl │ SERP │ Rank │ Schema │ Local │ Content │ AI │ Links │
│ (Crawl Observer) (OpenSERP) (SerpBear) (validator) (WP/Edge)  │
│  (Content Optimizer) (GEO tracker) (Backlink checker)         │
└───────┬───────────────────────────────────────────────────────┘
        │  when it needs writing, drafting or summarising
        ▼
   ┌──────────────┐
   │ Local LLM    │  Ollama + a small model (e.g. 7B–8B)
   └──────────────┘
```

**Why this shape?** Each tool can be upgraded, replaced or switched off without breaking the others. If you stop using a local-SEO generator next month, the dashboard keeps running.

---

## 3. Goals, non-goals and principles

**Goals**

- Run audits, rank tracking, keyword research, content briefs, schema and reporting for one or more client sites.
- Keep client data on infrastructure you control.
- Add capability in stages; never need every sidecar on day one.

**Non-goals**

- Replacing a paid index (Ahrefs, Semrush) for backlink depth.
- Exact search-volume figures. The platform provides directional estimates; exact volumes come from Google Keyword Planner.
- Fully automated publishing without human review.

**Principles**

1. **Licence-free by default.** Prefer MIT, Apache-2.0, BSD, GPL or AGPL components. Check each licence before adoption (Section 17).
2. **Owned data first.** Google Search Console (GSC) data for sites you control is the most reliable input. Third-party estimates are labelled as estimates.
3. **Human approval before anything changes a live site.** The WordPress fix plugin writes drafts or queues changes; a person approves.
4. **Modular sidecars.** Each sidecar has one primary interface (REST, CLI or MCP) and a documented fallback.
5. **Private by default.** Only the front desk is reachable from outside, and only over HTTPS with authentication.

---

## 4. Architecture and data flow

### 4.1 Component map

```
                        ┌────────────── Reverse proxy (Caddy, optional) ──────────────┐
                        │  https://seo.example.com  → seo-core:3000                  │
                        └──────────────────────────┬────────────────────────────────┘
                                                   │
┌──────────────────────────────────────────── private Docker network: seo-net ───────────────────────────────────────────┐
│                                                                                                                       │
│  ┌─────────────┐   REST    ┌──────────────┐   REST   ┌──────────────┐                                                 │
│  │ seo-core    │──────────▶│ crawlobserver│          │ openserp     │◀── SerpBear (rank tracking)                    │
│  │ (dashboard) │──────────▶│ (deep crawl) │          │ (SERP data)  │                                                 │
│  │ SQLite      │──────────▶│              │          └──────────────┘                                                 │
│  │             │   REST    └──────────────┘                                                                            │
│  │             │──────────▶ backlink-checker (REST/CLI)                                                                │
│  │             │──────────▶ content-optimizer (REST)                                                                   │
│  │             │──────────▶ schema-markup (static, nginx)                                                              │
│  │             │──────────▶ getcito / geo tracker (REST/MCP)                                                           │
│  │             │──MCP─────▶ trendzeist (AEO topics)                                                                    │
│  │             │──────────▶ scribae (job container, CLI) ──▶ ollama (LLM)                                              │
│  │             │──────────▶ gotenberg (optional, PDF)                                                                  │
│  └─────────────┘                                                                                                       │
└───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Shared storage

| Store | Used by | Notes |
|---|---|---|
| `data/seo-core/data.db` (SQLite) | Core dashboard | Master record. Backed up daily. |
| `data/crawlobserver/` | CrawlObserver | Its own DB, managed by the tool. |
| `data/serpbear/` | SerpBear | Its own DB. |
| `data/getcito/getcito.db` | GEO tracker | Its own DB. |
| `data/ollama/` | Ollama | Model files. Large; not backed up (re-pull instead). |
| PostgreSQL (optional) | Only if SQLite per-service becomes a bottleneck | Section 16. |

Rule: **the core dashboard never reads another tool's database directly.** It calls the tool's API and stores a copy of the result. This keeps tools replaceable.

### 4.3 Data flow: site audit

1. Add a site to the core. Connect Google Search Console (owned sites) and, optionally, Google Analytics 4.
2. Core runs a **baseline crawl** (health score, on-page checks) — this is the *shallow* mode.
3. Core calls CrawlObserver for a **deep crawl** (hreflang, Open Graph, canonical and redirect chains, indexability). Results come back as JSON and are merged into the same audit record.
4. Core calls the schema validator on sampled templates (product, article, local business).
5. Optional: SEO Lens MCP check adds extra issues (🔎 verify its check count and availability first).
6. Core stores the combined issue list, computes the health score and writes trend data.
7. Report generator produces a white-label PDF/CSV for the client.

### 4.4 Data flow: keyword and rank

1. Seed keywords enter the core (from GSC queries, manual list, or Autocomplete expansion).
2. Core pulls directional demand signals (Google Trends, Autocomplete).
3. OpenSERP returns live SERP results for each keyword and location.
4. SerpBear records positions over time and sends change alerts.
5. Core shows rank trend next to GSC impressions. **Where they disagree, GSC wins for owned sites.**

### 4.5 Data flow: content production

1. Keyword and question discovery: Trendzeist (AEO questions, content gaps).
2. Brief: Scribae + Ollama turns seed keywords and the user's own notes into a brief (outline, questions to answer, word-count range, internal-link suggestions).
3. Human writes or edits the draft. **The LLM drafts; a person publishes.**
4. Content Optimizer scores the draft against the top SERP competitors.
5. Schema generator produces JSON-LD for the page type.
6. Publish via WordPress (or manual paste). Re-check in 30 days.

---

## 5. Component reference

Each entry lists: purpose, what it replaces, interface, deployment, limits, risks.

### 5.1 Core orchestrator: All-In-One Free SEO Tool 🔎

- **Purpose:** the front desk. Dashboard, clients, sites, audits, rank tracking, keyword research, briefs, AI-visibility module, backlinks (GSC + Common Crawl), local landing-page support, white-label reports, WordPress fix plugin, multi-client team access.
- **Replaces:** free micro-tools, cloud audit engine, rank-tracking front end, keyword and brief tools, PDF/CSV reporting, multi-client management.
- **Interface:** web UI; REST API (🔎 confirm endpoints in its docs).
- **Deployment:** Docker, SQLite. Password-protected via `APP_PASSWORD` (set a long random value; see Section 10).
- **Claims to verify 🔎:** "96 built-in tools", MIT licence, four-step rank fallback (Search Console → SearXNG → Brave API → headless browser), Windows one-click installer.
- **Limits:**
  - Backlink index is smaller than Ahrefs or Semrush (GSC + Common Crawl only). Use Open-Backlink-Checker and Ahrefs Webmaster Tools for owned sites to widen coverage.
  - Search volumes are directional. Exact figures need Google Keyword Planner, which requires a Google Ads account (free to hold, but you must set up billing details and a Cloud project).
- **Risks:** the WordPress fix plugin can write to a live site. Restrict it to *draft or queued* changes, require approval, and keep a backup before every write batch (Section 12.3).

### 5.2 Rank-tracking fallbacks (what each feature does when a key is missing)

| Feature | Primary source | Fallback 1 | Fallback 2 | Notes |
|---|---|---|---|---|
| Owned-site query performance | GSC API | — | — | Most reliable. Needs verified property access. |
| Positions for any site | SerpBear via OpenSERP | Self-hosted SearXNG | Headless browser (rate-limited) | Scraped results are estimates. See Section 11. |
| Keyword demand | Google Trends (relative index) | Autocomplete | Keyword Planner (exact, with Ads account) | Trends is relative, not absolute volume. |
| Domain authority | Open-Backlink-Checker, offline dataset | Its free credit tier 🔎 | — | Authority scores are proprietary metrics; treat as a comparison, not a fact. |

### 5.3 Deep technical crawler: CrawlObserver 🔎

- **Purpose:** deep crawl with 45+ signals per page (title, canonical, meta, headings, hreflang, Open Graph, schema.org, images, links, indexability).
- **Interface:** REST API (primary); web UI for ad-hoc work.
- **Deployment:** runs its own database on first start. The Compose file below still mounts a volume so data survives container rebuilds.
- **Use it for:** sites with more than a few hundred URLs, hreflang checks, canonical chains, redirect loops.
- **Limit:** crawl politely. Set concurrency and delay to be gentle on small hosts; a 150,000-page crawl on a $5 VPS will be slow and can trip a host's rate limits. Schedule large crawls off-peak.

### 5.4 Schema and structured data: seo-schema-markup 🔎

- **Purpose:** generate and validate JSON-LD for Article, Product, Organization, BreadcrumbList, Event, LocalBusiness, Review and FAQPage.
- **Interface:** static web app (served by nginx) or iframe / API wrapper inside the core.
- **Important expectation-setting:** Google restricts FAQ rich results to a narrow set of sites and has deprecated HowTo rich results. Treat FAQ and HowTo markup as **content clarity and validation hygiene**, not a ranking lever. Check the current Google Search Central documentation before promising any rich result to a client.
- **Validation:** required fields are flagged red, recommended fields amber. Run it against your live templates after each theme or plugin update, not just once.

### 5.5 Local SEO bulk generation: WP Radius SEO or Programmatic SEO Engine 🔎

- **WP Radius SEO:** WordPress plugin; template-based location pages; CSV import; requires WordPress 6.0+ 🔎.
- **Programmatic SEO Engine:** generates city × service pages at the edge for static sites 🔎.
- **Use only when:** a business genuinely serves many locations and each page carries real local content (staff, photos, service specifics, reviews, opening hours).
- **⚠️ Policy risk:** thin, templated pages with swapped city names are the textbook example of scaled low-value content. See Section 11.2 before generating anything.

### 5.6 Content optimisation: Content Optimizer 🔎

- **Purpose:** content score across 7 categories, readability (Flesch, sentence length, passive voice, transition words), SERP competitor comparison (word count, headings, topics), entity coverage.
- **Interface:** Node.js service; REST.
- **Use it as a checklist, not a target.** A high score does not make a page rank. Clarity, first-hand detail and usefulness matter more. Aim for "useful and clear", not "score 100".

### 5.7 AI visibility / GEO / AEO tracking: GetCito and geo-aeo-tracker 🔎 ⚠️

- **Purpose:** track whether ChatGPT, Perplexity, Gemini, Google AI Overviews or Claude mention and cite your brand; sentiment, citations, competitor comparisons.
- **Interface:** CLI and/or MCP server (🔎 confirm).
- **The trade-off (read this):**
  - Official API access to these answer engines usually costs money. That breaks the zero-cost goal for this module.
  - Tools that query public interfaces may breach those services' terms, and their results can vary between runs.
  - **Recommendation:** run this module with a small, fixed prompt set, a clearly labelled "estimate" tag, and a monthly manual spot-check. Budget a small API spend if clients need reliable numbers.
- **llms.txt:** a proposed convention for telling AI tools about a site. Its adoption by major AI providers is not established. Publish one if it is cheap to do, but do not sell it as a proven ranking method.

### 5.8 Backlink intelligence: Open-Backlink-Checker 🔎

- **Purpose:** bulk domain authority, referring domains, anchor text, new and lost links, broken-link opportunities, competitor backlink comparison.
- **Data:** a bundled offline dataset for the top 500 domains; an API tier with a free credit 🔎 (verify amount and call count).
- **Use:** monthly link-gap reviews for clients; not a substitute for a full paid index.

### 5.9 SERP data: OpenSERP 🔎 ⚠️

- **Purpose:** one REST call returns structured results from several search engines (🔎 confirm the engine list).
- **Interface:** REST on port 7000 (internal only in this design).
- **⚠️ Policy risk:** most of these engines prohibit automated queries in their terms. Use low frequency (daily per keyword, not hourly), a fixed location set, and never for bulk scraping of other sites. Treat results as estimates.

### 5.10 Rank tracking: SerpBear 🔎 ⚠️

- **Purpose:** position tracking over time; change alerts; location and device segmentation.
- **Interface:** web UI plus API key (`APIKEY`).
- **Same policy caution as OpenSERP.** Keep keyword counts modest (for example, 100–300 per site) and schedule checks at quiet hours.

### 5.11 Content briefs and drafting: Scribae + Ollama 🔎

- **Purpose:** turns local Markdown notes into a content package: keywords, outline, FAQ questions, metadata, internal-link suggestions.
- **Interface:** CLI (primary). It speaks the OpenAI-compatible API, so it works with Ollama's compatible endpoint 🔎 (verify the base URL in its config).
- **Model choice:**
  - 7B–8B (Llama 3.x, Mistral): usable for briefs and outlines.
  - Smaller (Phi-3 class): usable on very small hardware; expect shallower output.
  - Larger models: better prose, but need more RAM or a GPU.
- **Rule:** the model proposes; the human edits. Never publish raw LLM output on a client site.

### 5.12 Topic discovery: Trendzeist-MCP 🔎

- **Purpose:** AEO question discovery and content-gap scoring from Google Trends, Autocomplete, Google News and Wikipedia.
- **Interface:** MCP server (tools: `aeo_opportunities`, `discover_topics` 🔎 confirm names).
- **Note:** the claim "results stay on your machine" is true for storage but not for the queries, which go to those public services.

### 5.13 Reporting and PDF: built-in + Gotenberg (optional)

- **Built-in:** white-label PDF and CSV from the core.
- **Gotenberg:** free, open-source HTML-to-PDF service (🔎 confirm current licence). Add only if you need templates the built-in report cannot produce.
- **Scheduling:** reports can be scheduled and emailed or shared by link. Use a share link with an expiry date, not a permanent public URL.

### 5.14 WordPress fix plugin (part of the core ecosystem) 🔎 ⚠️

- **Purpose:** write titles, meta descriptions and alt text back to WordPress.
- **Controls you must enable:**
  - Dry run first (show proposed diff; no write).
  - Changes queued for approval.
  - Snapshot of the original value stored for one-click undo.
  - Write only to an allow-listed set of fields.
- **Use a staging site** before the first live write.

### 5.15 Optional: SEO Lens (🔎 verify availability and licence)

- Adds an MCP-based audit with a claimed 106 checks. Treat as an optional second opinion. Do not let its findings override the core audit without a human check.

---

## 6. Integration contracts

One primary interface per tool. Alternates are listed for completeness.

| Tool | Primary interface | Alternate | Auth | Called by | Returns |
|---|---|---|---|---|---|
| Core | Web UI / REST | — | Session login | Users | Dashboard, reports |
| CrawlObserver | REST | Web UI | Local API key 🔎 | Core | Crawl JSON (URL, signals, status) |
| OpenSERP | REST (`/search`-style 🔎) | — | None (internal network only) | Core, SerpBear | SERP results JSON |
| SerpBear | REST | Web UI | `APIKEY` env | Core (read) | Positions by keyword/date |
| Open-Backlink-Checker | REST | CLI | Provider key if used | Core | Authority, links, anchors |
| Content Optimizer | REST | — | Internal | Core | Score, recommendations |
| Schema validator | Static app | iframe | None | Users, Core (optional) | Validation messages |
| Scribae | CLI (job) | Python wrapper | Model endpoint | Core (runs job) | Brief as Markdown/JSON |
| Ollama | REST (`/api/...`, OpenAI-compatible 🔎) | — | None (internal) | Scribae, Core | Completions |
| Trendzeist | MCP | — | None | Core AI agent | Topics, questions, gaps |
| GEO tracker | CLI or MCP 🔎 | REST | Provider key if used | Core | Visibility score, citations |
| Gotenberg | REST | — | None (internal) | Core | PDF bytes |
| WordPress | REST API (WP core) | — | Application password | Fix plugin | Writes (draft/queued only) |

**Versioning rule:** every sidecar call sends a header with the core's expected API version. A mismatch returns a clear error, not silent bad data.

**Timeouts:** 30 s for REST reads; 10 min for crawls (run as async jobs with polling).

---

## 7. Core data model (SQLite)

Minimal tables for the core. Names are suggestions.

- `clients` (id, name, contact, created_at)
- `sites` (id, client_id, domain, cms, gsc_property, ga4_property_id, created_at)
- `keywords` (id, site_id, term, locale, device, tracked_since)
- `rank_observations` (id, keyword_id, date, position, source, is_estimate)
- `audits` (id, site_id, started_at, finished_at, health_score, mode: shallow|deep)
- `audit_issues` (id, audit_id, url, check_id, severity, message, status: open|fixed|ignored)
- `gsc_daily` (site_id, date, query, page, clicks, impressions, ctr, position) — owned sites only
- `briefs` (id, keyword_id, created_at, model, body_md, status)
- `fix_queue` (id, site_id, url, field, old_value, new_value, status: proposed|approved|applied|reverted, created_by, approved_by, applied_at)
- `reports` (id, site_id, period, format, path, shared_until)
- `ai_visibility` (id, site_id, prompt, engine, date, mentioned, cited, sentiment, is_estimate)

**Retention:** keep raw crawl data 90 days, rank observations 2 years, audit summaries indefinitely.

---

## 8. Deployment

### 8.1 Folder layout

```
seo-platform/
├── docker-compose.yml
├── .env                  (secrets; never commit)
├── .env.example          (template; safe to commit)
├── Caddyfile             (reverse proxy; optional)
├── data/                 (persistent volumes; back up)
│   ├── seo-core/
│   ├── crawlobserver/
│   ├── serpbear/
│   ├── getcito/
│   └── ollama/           (large; re-pullable)
├── services/
│   ├── content-optimizer/   (cloned repo, built locally)
│   ├── backlink-checker/    (cloned repo, built locally)
│   └── scribae/             (cloned repo, built as job image)
├── static/
│   └── schema-markup/       (static files for nginx)
└── backups/
```

### 8.2 `.env.example`

```bash
# --- Core ---
APP_PASSWORD=change-me-to-a-long-random-string
CORE_PUBLIC_URL=https://seo.example.com

# --- SerpBear ---
SERPBEAR_API_KEY=change-me-random-32-chars
SERPBEAR_ADMIN_USER=admin
SERPBEAR_ADMIN_PASSWORD=change-me

# --- Ollama ---
OLLAMA_MODEL=llama3.1:8b          # pick one size that fits your RAM (Section 9)

# --- Optional provider keys (leave blank to disable that feature) ---
BRAVE_API_KEY=
SPECSTREAM_API_KEY=
OPENAI_API_KEY=                   # only if you enable a paid AI-visibility check

# --- Hostnames for the reverse proxy (optional) ---
DOMAIN=seo.example.com
```

Generate secrets with: `openssl rand -base64 32`

### 8.3 `docker-compose.yml` (hardened, v2)

```yaml
# docker-compose.yml — SEO platform v2
# Profiles:  core (always) · sidecars · ai · optional
# Only seo-core (and the optional proxy) publish ports to the host.
# VERIFY every image tag and port against the project's own docs before first run.
# Pin tags (or digests) once you have a working build.

name: seo-platform

x-logging: &logging
  driver: json-file
  options:
    max-size: "10m"
    max-file: "3"

x-common: &common
  restart: unless-stopped
  networks: [seo-net]
  logging: *logging

networks:
  seo-net:
    driver: bridge

services:

  # ---------- Core (front desk) ----------
  seo-core:
    <<: *common
    image: iamramgarhia/all-in-one-free-seo-tool:latest   # 🔎 VERIFY image name and pin tag
    env_file: .env
    ports:
      - "127.0.0.1:3000:3000"        # localhost only; the proxy reaches it
    volumes:
      - ./data/seo-core:/app/data
    healthcheck:
      test: ["CMD", "wget", "-qO-", "http://localhost:3000/"]
      interval: 30s
      timeout: 5s
      retries: 3
    profiles: [core]

  # Optional reverse proxy with automatic HTTPS
  proxy:
    <<: *common
    image: caddy:2
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./Caddyfile:/etc/caddy/Caddyfile:ro
      - ./data/caddy:/data
    depends_on: [seo-core]
    profiles: [core]

  # ---------- Sidecars (workshop tools) ----------
  crawlobserver:
    <<: *common
    image: seobserver/crawlobserver:latest                # 🔎 VERIFY image name
    volumes:
      - ./data/crawlobserver:/data
    # no published ports: reached by seo-core over seo-net
    profiles: [sidecars]

  openserp:
    <<: *common
    image: karust/openserp:latest                         # 🔎 VERIFY tag
    command: serve -a 0.0.0.0 -p 7000
    # internal only
    profiles: [sidecars]

  serpbear:
    <<: *common
    image: towfiqi/serpbear:latest                        # 🔎 VERIFY tag
    env_file: .env
    environment:
      - USER_NAME=${SERPBEAR_ADMIN_USER}
      - APIKEY=${SERPBEAR_API_KEY}
    ports:
      - "127.0.0.1:3030:3000"                             # local admin UI only
    depends_on: [openserp]
    profiles: [sidecars]

  trendzeist:
    <<: *common
    image: phalkmin/trendzeist-mcp:latest                 # 🔎 VERIFY image and MCP transport
    # internal only; MCP client connects over seo-net
    profiles: [sidecars]

  content-optimizer:
    <<: *common
    build: ./services/content-optimizer                   # built from cloned repo (🔎 or pin an image)
    # internal only
    profiles: [sidecars]

  backlink-checker:
    <<: *common
    build: ./services/backlink-checker                    # built from cloned repo (🔎)
    env_file: .env
    # internal only
    profiles: [sidecars]

  schema-markup:
    <<: *common
    image: nginx:alpine
    volumes:
      - ./static/schema-markup:/usr/share/nginx/html:ro
    ports:
      - "127.0.0.1:8088:80"                               # local only; or route via proxy
    profiles: [sidecars]

  # ---------- AI layer ----------
  ollama:
    <<: *common
    image: ollama/ollama:latest
    volumes:
      - ./data/ollama:/root/.ollama
    # no published ports; Scribae reaches it over seo-net
    # uncomment for NVIDIA GPU:
    # deploy:
    #   resources:
    #     reservations:
    #       devices: [{ driver: nvidia, count: all, capabilities: [gpu] }]
    profiles: [ai]

  scribae:
    <<: *common
    build: ./services/scribae                             # built from cloned repo (🔎)
    environment:
      - OPENAI_BASE_URL=http://ollama:11434/v1            # 🔎 VERIFY Ollama OpenAI-compatible path
      - OPENAI_API_KEY=ollama                             # placeholder; Ollama ignores it
      - SCRIBAE_MODEL=${OLLAMA_MODEL}
    # runs as a job, not a long-lived server:
    #   docker compose run --rm scribae scribae brief --input notes/ --out briefs/
    entrypoint: ["sleep", "infinity"]
    depends_on: [ollama]
    profiles: [ai]

  # ---------- Optional ----------
  gotenberg:
    <<: *common
    image: gotenberg/gotenberg:8                          # 🔎 VERIFY tag
    # internal only
    profiles: [optional]

  getcito:
    <<: *common
    image: getcito/getcito:latest                         # 🔎 VERIFY image; may be build-from-source
    environment:
      - DATABASE_URL=sqlite:////data/getcito.db
    volumes:
      - ./data/getcito:/data
    profiles: [optional]
```

**Start commands**

```bash
docker compose --profile core --profile sidecars up -d        # main platform
docker compose --profile core --profile sidecars --profile ai up -d   # + local LLM
docker compose ps                                              # check health
docker compose logs -f seo-core                                # watch core
```

### 8.4 `Caddyfile` (optional HTTPS front door)

```
{$DOMAIN} {
    reverse_proxy seo-core:3000
    encode gzip
    # Basic hardening
    header {
        Strict-Transport-Security "max-age=31536000"
        X-Content-Type-Options nosniff
        Referrer-Policy strict-origin-when-cross-origin
    }
}
```

Point the domain's DNS A record at the server before starting the proxy. Caddy requests the certificate automatically.

### 8.5 Access from your laptop without a public domain

Use an SSH tunnel instead of exposing ports:

```bash
ssh -L 3000:localhost:3000 you@your-server
# then open http://localhost:3000 in your browser
```

---

## 9. Hardware sizing (corrected)

| Tier | Setup | RAM | vCPU | Disk | Good for |
|---|---|---|---|---|---|
| **A. Core only** | Core + CrawlObserver + OpenSERP + SerpBear | 4 GB | 2 | 20 GB | 1–5 sites, weekly crawls, daily rank checks |
| **B. Full sidecars** | Tier A + Content Optimizer + backlink checker + schema + Trendzeist | 8 GB | 2–4 | 40 GB | Small agency, 5–20 sites |
| **C. With local LLM (CPU)** | Tier B + Ollama with a 7B–8B model | 16 GB | 4+ | 60 GB | Briefs and drafts on-box; slower responses |
| **D. With local LLM (GPU)** | Tier B + GPU host | 16 GB + GPU | 4+ | 60 GB | Responsive drafting |

Notes:
- A 7B model quantised to 4-bit needs roughly 4–6 GB of RAM *by itself*. That is why Tier A (4 GB) cannot run a 7B model.
- Smaller models (Phi-3 class) fit in about 2–3 GB but produce shallower briefs.
- Keep at least 2 GB free for the OS and Docker.
- **Cheapest realistic setups:** Oracle Cloud Always Free (ARM, check current limits), or a small Hetzner Cloud VPS (check current plan names; cheapest plans change). Verify current pricing before you budget.

---

## 10. Security

1. **Secrets:** keep `.env` out of version control. Use a password manager. Rotate `APP_PASSWORD` and `APIKEY` every 6 months or after staff changes.
2. **Network:** only the core (and optional proxy) publish ports. Everything else lives on `seo-net`. Verify with `docker compose ps` and `ss -tlnp`.
3. **Access:** use HTTPS via the proxy, or an SSH tunnel. Never expose the core over plain HTTP.
4. **Multi-user:** create one account per staff member and give client-scoped access. Do not share a single login.
5. **Updates:** pin image tags; review changelogs monthly; test updates on a staging copy first.
6. **Least privilege for integrations:** GSC and GA4 service accounts get read-only access. WordPress application passwords get a role with only the editing rights needed.
7. **Logs:** rotate (already configured above). Do not log API keys. Check that the core redacts them.
8. **Backups:** see Section 12.5. A backup you have never restored is not a backup.
9. **Crawler etiquette:** identify your crawler user agent with a contact URL; honour `robots.txt` for crawl decisions on sites you do not own; rate-limit.

---

## 11. Legal, policy and compliance

This section matters more than the technical design. Read it before running client work.

### 11.1 Terms of service and scraping

- Google, Bing and other engines prohibit automated querying in their terms. Tools that scrape result pages carry that risk.
- Mitigations: low frequency, small keyword sets, daily (not hourly) checks, clear "estimate" labels, and GSC as the source of truth for any site you manage.
- Google Autocomplete and Trends have unofficial endpoints. Use them sparingly and do not republish raw dumps.
- Public AI answer interfaces: see Section 5.7.

### 11.2 Programmatic and local pages

Google's spam policies name **scaled content abuse**: generating many pages that offer little unique value, mainly to manipulate rankings. City × service pages with swapped names are a common example.

Rules before generating any location pages:
1. Each page must have at least several unique facts (team, photos, reviews, service specifics, pricing, hours, local projects).
2. Do not use spintax to make text "unique". Spun text reads badly and is easy for search engines to recognise as low quality.
3. Only create pages for locations you actually serve.
4. Review a random sample of 10% of generated pages before publishing.
5. Do not generate pages for cities where you have no business presence.

### 11.3 Rich results and schema

- Schema must match the visible content on the page. Marking up reviews that are not visible, or a price that differs from the page, violates structured-data guidelines.
- FAQ and HowTo rich results have been restricted or deprecated. Check the current Google documentation before selling them.

### 11.4 AI-written content

- Publishing LLM output without edits is a quality risk and, for some clients, a disclosure matter. Set a policy: every AI-assisted draft gets a human edit and fact check, and the client knows when AI was used.
- Never ask the model to invent statistics, quotes or case studies. Require every factual claim to link to a source.

### 11.5 Personal data

- GSC and GA4 data about real users is personal data in many jurisdictions. Store the minimum needed, restrict access, and set retention (Section 7).
- Kenya's Data Protection Act (2019) and the EU GDPR both apply to personal data processing; if you process data for clients, confirm your obligations with a qualified adviser. This document is not legal advice.

### 11.6 Licences

Confirm the licence of every component before deployment. Record the licence in `docs/licences.md`. Commercial reuse for white-label reports must be allowed by each component's licence.

---

## 12. Operational workflows

### 12.1 Daily agency routine (15–30 minutes)

1. Check overnight rank changes (SerpBear) and any health-score drops (core).
2. Review the AI-visibility spot-check digest (weekly is enough for most clients).
3. Approve or reject queued fixes (fix queue).
4. Update the content calendar: which brief is being drafted, which draft is awaiting edit.

### 12.2 New client onboarding (half a day)

1. Create client and site in the core.
2. Connect GSC (grant read access to the service account) and GA4.
3. Run shallow audit, then deep audit (CrawlObserver).
4. Record baseline: health score, top 20 queries, top 10 pages, rank for 20–50 keywords.
5. Save the baseline as a PDF report and note the date. Future reports compare against it.

### 12.3 Applying technical fixes safely

1. Export the fix list (CSV) from the core.
2. Run the WordPress plugin in **dry run**; review proposed diffs.
3. Take a full site backup (database and files).
4. Apply on staging. Check pages render and schema validates.
5. Apply on production in batches of 20–50 URLs. Re-crawl the batch.
6. If a batch harms traffic, use the one-click revert.

### 12.4 Content production

1. Trendzeist finds questions and gaps.
2. Scribae drafts a brief from keyword and notes.
3. Writer drafts; Content Optimizer scores against competitors; writer revises.
4. Schema validator checks markup.
5. Editor fact-checks and approves.
6. Publish; schedule a 30-day rank and GSC check.

### 12.5 Backups and restore

**Daily (automated, cron on the host):**

```bash
#!/usr/bin/env bash
# /opt/seo-platform/backup.sh — run daily at 02:30
set -euo pipefail
STAMP=$(date +%Y%m%d-%H%M)
DEST=/opt/seo-platform/backups
mkdir -p "$DEST"
# SQLite-safe copy for the core DB
docker compose -f /opt/seo-platform/docker-compose.yml exec -T seo-core \
  sh -c 'sqlite3 /app/data/data.db ".backup /app/data/backup.db"' || true
cp /opt/seo-platform/data/seo-core/backup.db "$DEST/core-$STAMP.db" 2>/dev/null || \
  cp /opt/seo-platform/data/seo-core/data.db "$DEST/core-$STAMP.db"
# Config and small data
tar -czf "$DEST/config-$STAMP.tgz" -C /opt/seo-platform .env docker-compose.yml Caddyfile data/serpbear data/crawlobserver data/getcito 2>/dev/null || true
# Keep 14 days
find "$DEST" -type f -mtime +14 -delete
```

Adjust paths and the SQLite command to your core's actual database location (🔎 verify). Copy `$DEST` off the server (second provider or local drive) weekly.

**Restore test (monthly):** restore into a scratch directory, start one container against it, and confirm a known client record exists.

**Do not back up** `data/ollama/` (re-pull the model instead).

### 12.6 Monthly maintenance

- Update images (pinned tags, changelog review, staging test).
- Re-run the restore test.
- Review keyword lists: remove dead terms, add new ones from GSC.
- Review licence file and any provider terms that changed.

---

## 13. Quality gates (exit criteria per phase)

A phase is done only when its gate passes.

| Phase | Gate |
|---|---|
| 1. Core | Dashboard reachable only over HTTPS or tunnel; login works; GSC data for one owned site appears; backup script runs and restores in a test. |
| 2. Deep crawl & SERP | CrawlObserver returns results for a 500-URL test site; OpenSERP returns results for 20 test keywords; SerpBear shows positions with dates. |
| 3. Content & AI | Ollama answers a test prompt within 60 s on the target hardware; Scribae produces a brief for one keyword; Content Optimizer scores a sample draft. |
| 4. Schema, local & links | Schema validator passes a sample of each template type; one local page passes a manual quality review (Section 11.2); backlink checker merges one domain's data into the core. |
| 5. AI visibility & reporting | GEO tracker returns a score for a fixed prompt set; a white-label PDF renders correctly; scheduled report sends; restore test passes. |

---

## 14. Phased build plan (10 weeks, solo operator)

Realistic timing assumes about 10–15 hours a week. Double it if you are also running client work.

| Week | Phase | Tasks | Gate |
|---|---|---|---|
| 1–2 | **Phase 1: Core** | Server hardening; Docker; core deploy; GSC/GA4; first shallow audit; first rank set-up; backup script; WordPress plugin in dry run | Gate 1 |
| 3–4 | **Phase 2: Deep technical & SERP** | CrawlObserver; OpenSERP; SerpBear; core–CrawlObserver integration; first deep audit | Gate 2 |
| 5–6 | **Phase 3: Content & AI** | Ollama and model choice; Scribae; Content Optimizer; Trendzeist; first brief-to-draft cycle | Gate 3 |
| 7–8 | **Phase 4: Schema, local, links** | Schema validator (static); local-page tool *only if needed*; Open-Backlink-Checker | Gate 4 |
| 9–10 | **Phase 5: AI visibility & reporting** | GEO tracker (with policy decision from §5.7); scheduled reports; monitoring; final restore test | Gate 5 |

**Skip rule:** if a client does not need local pages, skip that tool entirely. Every phase is optional except Phase 1.

---

## 15. Monitoring

- **Uptime:** an external uptime check on the core URL (free tiers exist).
- **Container health:** `docker compose ps` daily; alert if any service is `unhealthy` (a simple cron script that emails you is enough).
- **Disk:** alert at 80%. Crawl data and Ollama models fill disks quickly.
- **Backups:** alert if the latest backup file is older than 26 hours.
- **Rank and traffic anomalies:** GSC clicks drop more than 30% week-on-week → investigate before anything else.

---

## 16. Scaling and upgrade paths

- **More clients:** add RAM first; SQLite handles a few dozen sites comfortably. Move to PostgreSQL when write contention or report times become a problem. Sidecars that support Postgres (🔎 check) can share one instance.
- **More crawling:** run CrawlObserver on a separate VPS and point the core at its URL.
- **More AI workload:** move Ollama to a GPU host; keep the core where it is.
- **Team access:** the core's team features (🔎 confirm limits) cover small agencies; larger teams may need SSO, which is outside this design.

---

## 17. Licence and version register

Create `docs/licences.md` and keep it current.

| Component | Licence 🔎 | Version pinned | Last checked |
|---|---|---|---|
| All-In-One Free SEO Tool | MIT (claimed) | | |
| CrawlObserver | 🔎 | | |
| OpenSERP | MIT (claimed) | | |
| SerpBear | 🔎 | | |
| seo-schema-markup | 🔎 | | |
| WP Radius SEO | 🔎 (check WordPress plugin licence) | | |
| Programmatic SEO Engine | 🔎 | | |
| Content Optimizer | 🔎 | | |
| GetCito / geo-aeo-tracker | 🔎 (claimed MIT for one) | | |
| Open-Backlink-Checker | 🔎 | | |
| Scribae | 🔎 | | |
| Ollama | MIT | | |
| Trendzeist-MCP | 🔎 | | |
| Gotenberg | 🔎 (claimed MIT) | | |
| Caddy | Apache-2.0 | | |
| nginx | BSD-2-Clause | | |

---

## 18. Limitations and mitigations

| Limitation | Mitigation |
|---|---|
| Backlink index smaller than Ahrefs or Semrush | Pair with Open-Backlink-Checker and Ahrefs Webmaster Tools (owned sites). Present link data as "directional" to clients. |
| Keyword volumes are directional | Keyword Planner for exact figures (needs an Ads account). Label all other numbers as estimates. |
| Rank data from scraping is an estimate | Use GSC for owned sites. Keep scraped keyword counts low. Label estimates. |
| AI visibility data varies between runs and may violate terms if scraped | Fixed prompt set; monthly spot-checks; budget an official API if clients need reliable numbers. |
| Local LLM quality below cloud models | Use an 8B model for outlines and briefs; humans write final prose. |
| Some sidecars need separate databases | Accept per-tool SQLite. Move to a shared PostgreSQL only when needed. |
| Desktop-only features (robots.txt editor, visualisation) | Use a separate desktop tool for those tasks; they are not part of the server stack. |
| Features and counts are vendor claims | Verify on the project's docs before selling them. Tag 🔎 until verified. |
| Single operator = single point of failure | Documented runbook; monthly restore test; a second person trained on restore. |

---

## 19. Go-live checklist

Tick every item before the first client goes live.

- [ ] Every image tag verified and pinned (or built from a pinned commit).
- [ ] `.env` contains no default passwords; secrets generated with `openssl rand`.
- [ ] Only the core and proxy publish ports (`docker compose ps` and `ss -tlnp` confirm).
- [ ] HTTPS works, or the SSH tunnel is tested.
- [ ] Backup script runs; a test restore succeeded this month.
- [ ] GSC access granted to a service account with read-only rights.
- [ ] WordPress plugin tested on staging in dry-run mode; undo tested.
- [ ] Licence register complete for every component in use.
- [ ] Rank-tracking keyword count and check frequency set within Section 11.1 limits.
- [ ] Local-page generation disabled unless Section 11.2 rules are written into the workflow.
- [ ] Client has been told which numbers are estimates.
- [ ] Monitoring alerts configured (Section 15).
- [ ] Runbook written: how to restart, restore, rotate secrets, add a client.

---

## 20. Glossary (plain English)

- **Sidecar:** a separate tool that runs alongside the main dashboard and does one job.
- **REST API:** a web address you can call with a program to request data (for example, "give me the crawl results for this site").
- **MCP (Model Context Protocol):** a standard that lets an AI assistant call tools in a structured way.
- **SERP:** search engine results page.
- **Rank tracking:** recording where your page appears for a keyword on different days.
- **GSC (Google Search Console):** Google's free tool that shows how your own site performs in search. The most reliable source for owned sites.
- **JSON-LD / schema markup:** structured data in a page's code that describes its content to search engines.
- **Hreflang:** a tag that tells search engines which language version of a page to show to which audience.
- **Canonical:** the tag that says which URL is the "main" version of a page.
- **Crawl:** a program visiting pages on a site, recording what it finds.
- **Spintax:** a template trick that swaps words to create many "unique" versions of a text. Usually low quality; avoid.
- **Quantised model:** a smaller, compressed version of an AI model that needs less memory.
- **Docker Compose:** a file that describes several containers and how they run together.
- **Reverse proxy:** a server in front of the platform that handles HTTPS and forwards requests inside.
- **Health score:** a single 0–100 summary of audit issues. Useful for trends; not a ranking prediction.

---

## 21. Summary

The platform is a **front desk** (the core dashboard) with **specialist workshop tools** around it, a **local assistant** for drafting, and a **private network** that keeps internal tools out of public reach. Its cost is low in licences, not zero in time, hosting or policy risk. The three things that decide whether it works for clients are:

1. **Honest data labelling**: owned data beats estimates, and estimates are always marked.
2. **Human approval** before anything changes a live site or publishes.
3. **Staying inside the policies** of search engines and AI services, especially for scraping, programmatic pages and AI measurement.

Build it in phases, pass each gate, and verify every 🔎 item before you sell it.
