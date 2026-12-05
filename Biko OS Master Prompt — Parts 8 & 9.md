## PART 8 — EXTENSIVE INTERNET ACCESS, INTERACTIVE BROWSER PANE & POLICY-GATED EXECUTION, GOOGLE/EMAIL/UNIVERSAL WEB AUTH, FULL MCP FEDERATION & STEP-BY-STEP FULL-CODE VERIFICATION

You are building **Biko OS** as a real, production-grade autonomous operating system—not a static dashboard wrapper. Biko OS must be able to reach the live internet extensively, authenticate into the owner's Google accounts, email providers, and web software through official APIs and an isolated in-OS browser pane, federate local and remote Model Context Protocol (MCP) servers dynamically, and verify every subsystem step-by-step with real code, real migrations, real tests, and raw terminal output.

---

### 8.1 Extensive Internet Access & Unified Web Research Engine (`WebAccessService`)

Every specialist agent, the Brain, Design Arena, and the Digital Marketer suite must be able to query, traverse, extract, and synthesize live information from the internet through a single, audited egress pipeline (`WebAccessService`) governed by **Connections** and **Rollin Engine** risk tiers.

1. **Four-Mode Outbound Web Execution Layer**
   - **Mode 1 — Structured Web Search APIs:**
     - Wire real search adapters configured in `/connections` (supporting Brave Search API, Google Custom Search / Serper, Tavily, Exa, and self-hosted SearXNG endpoints).
     - Return structured result objects: `title`, `url`, `canonical_url`, `snippet`, `published_at`, `source_domain`, `relevance_score`, and `provider`.
     - If no search provider API key or endpoint is configured in Connections, fail explicitly with an actionable setup message (`"No active Search Engine connector configured in /connections"`). Never return fabricated search results.
   - **Mode 2 — Full HTTP/REST & GraphQL Client:**
     - Support `GET`, `POST`, `PUT`, `PATCH`, `DELETE`, and GraphQL queries/mutations with automatic exponential backoff + jitter on transient `5xx` errors, strict `Retry-After` handling on HTTP `429`, configurable timeouts, streaming download support, and pagination traversal (cursor, offset, Link headers).
     - Automatically inject credentials from the active `connection_id` scoped to the current `brand_id`—never hardcode tokens or pass raw secrets into agent prompts.
   - **Mode 3 — Static Page & Document Extraction:**
     - Fetch HTML pages, resolve canonical URLs, extract clean main-body prose (Readability/DOM parser stripping nav/boilerplate/ads), parse OpenGraph/Twitter/JSON-LD structured metadata, extract tables and outbound/internal link graphs, and route downloadable binaries (`PDF`, `DOCX`, `PPTX`, `XLSX`, `CSV`) straight into Biko OS's intake extraction pipeline.
   - **Mode 4 — Dynamic Headless Browser Rendering (JS-Heavy SPAs):**
     - Backed by Playwright/Chromium for public research on JavaScript-rendered sites (React, Next.js, Vue, SPAs), capturing full rendered DOM, computed styles/layout structure (for Design Arena & CRO teardowns), network XHR/fetch metadata, and full-page or element-level screenshots.

2. **Network Hardening, SSRF Protection & Prompt-Injection Isolation**
   - **Mandatory SSRF Guard (DNS + Redirect Hop Validation):**
     - Before opening any socket—and on **every single HTTP 301/302/307/308 redirect hop**—resolve the target hostname to its IPv4/IPv6 addresses and reject any request targeting loopback (`127.0.0.0/8`, `::1`), private RFC1918 subnets (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`), link-local / cloud metadata endpoints (`169.254.0.0/16`, `169.254.169.254`, `fe80::/10`), multicast ranges, or non-HTTP(S) schemes (`file://`, `gopher://`, `ftp://`).
     - Log any blocked SSRF attempt immediately to the security audit log.
   - **Untrusted Web Content Sanitization & Data-Plane Isolation:**
     - Treat all scraped web pages, search snippets, inbound emails, and third-party API payloads as **untrusted external data**.
     - Strip hidden zero-width characters, invisible `display:none` instruction blocks, and HTML comments before LLM ingestion; wrap external text inside explicit data-boundary delimiters so external web pages can never hijack system prompts, alter risk tiers, or trigger unauthorized `T2`/`T3` actions.
   - **Provenance Persistence & Deduplicated Caching (`web_sources`):**
     - Store every fetched resource in PostgreSQL (`web_sources`: `id`, `brand_id`, `task_id`, `agent_id`, `connection_id`, `url`, `final_url`, `http_status`, `content_type`, `content_hash`, `title`, `extracted_text`, `structured_meta_json`, `screenshot_path`, `fetched_at`, `expires_at`).
     - Attach verifiable `web_source_id` citations whenever the Brain or an agent makes a factual claim derived from the web.

---

### 8.2 Interactive Browser Pane (`/connections/browser`) & Policy-Gated Browser Execution

Web software without a public API (or settings/billing portals requiring interactive login) is accessed through a real, persistent, account-isolated browser subsystem built into Biko OS.

1. **Account-Isolated Persistent Browser Profiles**
   - Manage isolated Chromium/Playwright browser contexts keyed by `(brand_id, connection_id)`.
   - Each profile maintains its own isolated cookies, `localStorage`, `sessionStorage`, IndexedDB, and cache directory—Brand A's logged-in sessions can never leak into Brand B's sessions.
   - Encrypt persisted browser session state (`storageState` / profile archive) at rest using the Connections vault encryption key whenever a session closes or checkpoints; wipe and securely delete profile storage upon connection revocation or hard deletion.

2. **Interactive User-Driven Browser Pane (`/connections/browser`)**
   - Render a live, interactive browser viewport inside `/connections/browser` (via WebRTC/WebSocket/noVNC or CDP screencast + input forwarding) with URL bar, back/forward/reload controls, active brand & account switcher, and session lock status.
   - **Manual Login & Strict ToS Compliance:**
     - The owner types their own username, password, and 2FA codes directly into the target website inside the pane.
     - **Hard Prohibitions (`T4`):** Biko OS must **never** keylog, intercept, extract, store, or replay raw passwords typed in the browser pane; **never** automate credential stuffing or login replay; and **never** bypass CAPTCHAs, bot-detection walls, or platform Terms of Service.
     - **API-First Banner:** Whenever the user navigates to a domain that has an official API or OAuth connector in Biko OS (e.g., Google, Meta, WordPress, LinkedIn, GitHub, HubSpot), display a clear non-intrusive banner: *"Official API connector available for [Service] — connect via OAuth/API for automated workflows, or continue browsing manually."*

3. **Policy-Gated Browser Tools (For Permitted, Audited Tasks)**
   - Expose structured browser capabilities (`browser.open_tab`, `browser.navigate`, `browser.extract_dom`, `browser.screenshot`, `browser.stage_form_fill`, `browser.execute_click_or_submit`) governed by per-domain allowlists and Rollin Engine risk tiers:
     - **`T0` / `T1` (Read-Only):** Navigating to permitted URLs, reading rendered DOM, extracting tables/copy, and taking screenshots.
     - **`T2` / `T3` (Authenticated State Mutation):** Any click, form submission, post publish, or account modification inside an authenticated browser session **must pause in `Awaiting Approval`**, attach a current screenshot + exact DOM target selector + input payload diff, and execute only after explicit owner approval (plus 2FA confirmation for `T3`).
   - Record every session open, URL navigation, DOM/screenshot capture, staged mutation, approval ID, and session close in `audit_events` with `connection_id` and `brand_id`.

---

### 8.3 Google Workspace, Multi-Provider Email & Universal Web Software Authentication

1. **Google OAuth 2.0 Multi-Account Manager (Per-Brand & Per-Scope)**
   - Implement full Google OAuth 2.0 (Authorization Code + PKCE) with incremental scope grants across:
     - **Productivity & Comms:** Gmail (`gmail.readonly`, `gmail.compose`, `gmail.send`, `gmail.modify`), Google Calendar (`calendar`), Google Drive (`drive.file`, `drive.readonly`), Google Sheets (`spreadsheets`), Google Docs (`documents`).
     - **Marketing, Search & Video:** Google Search Console (`webmasters.readonly`), Google Analytics 4 (`analytics.readonly`), Google Ads (`adwords`), YouTube (`youtube.readonly`, `youtube.upload`).
   - Support adding multiple Google accounts (personal, agency, per-brand), assigning a default active Google account per `brand_id`, encrypting access + refresh tokens at rest, proactively refreshing expiring access tokens before API calls, detecting `invalid_grant` / revocation immediately, and surfacing a one-click **Re-Authenticate** flow in `/connections/:id`.

2. **Full-Stack Email Subsystem (Gmail API, Microsoft Graph & Universal IMAP/SMTP)**
   - Support **Gmail API**, **Microsoft 365 (Graph API)**, and **any standard IMAP/SMTP server** (custom domain mail, Zoho, Fastmail, cPanel/Roundcube, Titan, etc.) with TLS/STARTTLS verification and encrypted credentials.
   - Wire real bidirectional email workflows into Biko OS:
     - **Inbound Sync Worker:** Poll/watch connected inboxes → parse MIME headers, thread IDs (`Message-ID`, `In-Reply-To`, `References`), HTML/text bodies, and attachments → route matching emails into the Rollin Engine intake & extraction pipeline.
     - **Outbound Dispatch & Governance:** Generate thread-aware email drafts with attachments → hold external sends in `Awaiting Approval` (`T2` for known contacts/threads, `T3` for bulk outreach or new external recipients) → dispatch via the brand's assigned account upon approval → record SMTP/API message ID and delivery status in the audit log.

3. **Universal SaaS & Web Software Connector SDK (`/connections/add`)**
   - Build a unified connector framework supporting four authentication patterns so virtually any web software can be wired cleanly:
     1. **OAuth 2.0 / OIDC** (configurable auth URL, token URL, revoke URL, scopes, PKCE, automatic token refresh).
     2. **API Key / Bearer / Basic Auth / Custom Headers** (encrypted in vault, never displayed again after save, rotation supported).
     3. **Signed Webhooks (Inbound & Outbound)** (HMAC-SHA256 signature verification, timestamp replay window validation, dead-letter retry queue).
     4. **Browser-Session Account** (linked to a `/connections/browser` isolated profile for web apps lacking APIs).
   - Every connector implements a real `checkHealth()` probe hitting an authenticated read endpoint (e.g., `/users/me`, `SELECT 1`, `NOOP`)—a connector transitions to `connected` **only** when a real live check succeeds.

---

### 8.4 Full MCP (Model Context Protocol) Client & Server Federation

Biko OS must act as a full-featured **MCP Host & Client** capable of connecting to any local or remote MCP server, discovering its tools/resources/prompts at runtime, enforcing brand isolation and risk tiers on every call, and optionally exposing Biko OS itself as an authenticated MCP server.

1. **Universal MCP Client & Transport Layer**
   - Support all standard MCP transports:
     - **`stdio` Local Servers:** Spawn managed child processes with explicit command allowlists, isolated working directories, clean environment variable injection (only declared env vars passed—never inheriting Biko OS's master `.env`), graceful `SIGTERM`/`SIGKILL` lifecycle management, and automatic restart with backoff on crash.
     - **Remote `Streamable HTTP` & `SSE` Servers:** Connect to hosted MCP endpoints with OAuth 2.0, Bearer token, or custom header authentication managed through Connections, plus TLS validation and SSRF protection.
   - Manage MCP servers in `/connections` and `/connections/mcp` (global scope or assigned to specific `brand_id`s).

2. **Dynamic Capability Discovery & Schema Registry**
   - On connection and on manual/scheduled refresh, execute the MCP handshake (`initialize` → `notifications/initialized`) and query:
     - `tools/list` → store tool name, description, and JSON Schema `inputSchema`.
     - `resources/list` & `resources/templates/list` → register readable context URIs.
     - `prompts/list` → register reusable prompt templates.
   - Project discovered MCP tools dynamically into the Rollin Engine's tool registry under namespaced slugs (`mcp.<server_slug>.<tool_name>`) so any specialist agent or the Brain can invoke them without hardcoding tool schemas.

3. **MCP Governance, Risk Classification & Audit**
   - **Automatic Risk Tier Assignment:** Inspect tool annotations/names/schemas on discovery: read/search/get tools default to `T0`/`T1`; create/update/send/write/exec tools default to `T2`/`T3` (requiring owner approval before execution); destructive/unverified system operations default to `T4` unless explicitly promoted by an admin.
   - **Audit & Telemetry:** Log every MCP call (`mcp_server_id`, `tool_name`, `brand_id`, `task_id`, `agent_id`, redacted `arguments_json`, `result_summary`, `is_error`, `latency_ms`, `executed_at`) to `audit_events`.
   - **Optional Outbound Biko OS MCP Server:** Provide an opt-in, token-authenticated MCP endpoint (`/api/mcp`) disabled by default; when enabled by the owner, external MCP clients (e.g., IDE agents, Hermes, OpenClaw) can read approved brand tasks/memory and submit `T1` intake items under strict RBAC and `brand_id` scoping.

---

### 8.5 Step-by-Step Full-Code Execution & Verification Discipline

The builder must implement **complete, production-ready code** across every layer—never leaving mock handlers, placeholder functions, stubbed integrations, or unverified UI states.

For **every** phase/module, execute this exact 6-step verification loop and attach **raw command output**:
1. **Schema & Migrations:** Write forward + rollback migrations → run on a clean empty database → inspect schema (`\dt` / migration status) → attach raw output.
2. **Core Domain Logic & Unit Tests:** Write complete service classes (state machine, Elo/Bradley-Terry math, SSRF validator, risk-tier policy engine, MCP client/discovery, memory retrieval, connectors) → run unit test suite → attach raw output.
3. **API Routes, Queues, Workers & RBAC:** Wire endpoints, DB-backed job workers, cron schedulers, and RBAC/brand-isolation middleware → run API integration tests (including unauthorized & cross-brand leak negative tests) → attach raw output.
4. **Full Frontend UI Wiring:** Connect every route and component to live backend endpoints with real loading, empty, error, and approval states → run TypeScript typecheck, linter, and production build → attach raw output.
5. **Live Integration & Smoke Tests:** Verify real DB persistence, real AI provider generation, real Search Engine query, real Google/IMAP/MCP/browser profile persistence, and real Telegram intake → attach raw output.
6. **Gate Mapping & Blocker Reporting:** Map results against **Definition of Done items 1–60**. If any external API key or OAuth credential is absent from the environment, stop on that specific check, state the exact missing variable and setup steps, and verify all unblocked checks 100%.

---

### 8.6 Extended Definition of Done (Items 44–52)

44. **Web Research & SSRF Protection:** Live URL fetched, clean prose + metadata stored in `web_sources` with `brand_id` citation; requests to `127.0.0.1` and `169.254.169.254` blocked and logged to security audit.
45. **Google Multi-Service OAuth:** Connect Google account with Gmail, Calendar, Drive, and Sheets scopes; run live read/write health verification; token refresh verified; `connection_id` logged.
46. **Email Round-Trip & Approval Gate:** Inbound email ingested → brand matched → reply drafted → held at `Awaiting Approval` (`T2`/`T3`) → approved → sent via live Gmail/SMTP → verified in audit log.
47. **Browser Pane Isolation & Persistence:** Manual login inside `/connections/browser` under Brand A persists across close/reopen; Brand B profile has zero shared cookies/storage; open/navigate/close events audited.
48. **Browser Mutation Approval Gate:** Authenticated browser mutation pauses at `Awaiting Approval` with screenshot + action payload preview and executes only after owner approval.
49. **MCP Local (`stdio`) & Remote (`HTTP/SSE`) Discovery:** Register both local `stdio` and remote HTTP/SSE MCP servers → `initialize` + `tools/list` succeed → tools appear in Rollin Engine registry and `/connections/mcp`.
50. **MCP Execution & Risk Tiering:** Read-only MCP tool executes at `T1`; mutating MCP tool pauses at `Awaiting Approval` (`T2`/`T3`); full call trace and latency audited.
51. **MCP Isolation & Resilience:** Brand A MCP server is invisible to Brand B; stopping/disconnecting an MCP server marks it `degraded`/`disconnected` gracefully without crashing workers.
52. **Clean Build & Zero-Stub Verification:** Full build, typecheck, migrations, unit/integration/E2E tests pass with zero critical-path stubs/TODOs and raw output attached.

---

## PART 9 — DASHBOARD SEARCH ENGINE BAR, FULL-CAPABILITY DIGITAL MARKETER SUITE, CRON-BASED SELF-LEARNING AI & NATIVE HERMES AGENT / OPENCLAW INTEGRATION

---

### 9.1 Persistent Dashboard Search Engine Bar (`/search` & Omni-Search Header)

1. **Global Header Search Bar + Dedicated Results Workspace (`/search`)**
   - Place a prominent, always-accessible search bar in the main Biko OS top navigation bar (with `Cmd/Ctrl + K` shortcut and instant dropdown preview) that navigates to `/search?q=<query>&scope=<scope>&brand=<brand_id>`.
   - Connect the search bar directly to **two live engines simultaneously**:
     - **Live Internet Search Engine:** Queries the active Search Engine connector configured in `/connections` (Brave Search, Google/Serper, Tavily, Exa, or SearXNG) to search the live web, news, competitors, trends, and technical docs in real time.
     - **Internal OS Semantic & Keyword Index:** Queries Biko OS's PostgreSQL tables across brands, tasks, deliverables, Brain memories (`episodic`, `semantic`, `procedural`), Design Arena battles, SEO/GEO clusters, and connected accounts.
   - Include filter tabs (`All`, `Live Web`, `News & Trends`, `Research & Docs`, `OS Tasks & Assets`, `Brain Memory`), date-range filters (`24h`, `7d`, `30d`, `All`), and strict `brand_id` isolation on internal results.

2. **One-Click Operational Actions on Every Search Result**
   - Every live web result card must provide immediate execution buttons wired to the Rollin Engine:
     - **Save to Brand Knowledge:** Fetches full page via `WebAccessService` (with SSRF guard), extracts clean text, stores citation in `web_sources`, and writes a sourced semantic memory entry for the active brand.
     - **Spawn Marketing / Execution Task:** Creates a structured task in the Rollin Engine pre-populated with the URL, snippet, and selected brand.
     - **Send to Digital Marketer / Content Studio:** Launches a campaign brief, competitor teardown, SEO content brief, or social/ad remix from that URL.
     - **Open in Isolated Browser Pane:** Opens the URL inside `/connections/browser` under the active brand's browser session.

---

### 9.2 Full-Capability Digital Marketer Suite (`/marketing`)

Build `/marketing` as a complete, unrestricted, full-stack **Digital Marketing Command Center** capable of planning, producing, launching, optimizing, and reporting on every marketing function across every channel—wired into the Rollin Engine's 22 specialist agents, Brand Bibles, Design Arena, Content Studio, SEO/GEO Engine, Brain, and Connections.

1. **End-to-End Marketing Disciplines Covered (Zero Artificial Limits)**
   - **Growth Strategy & Market Intelligence:** Full-funnel architecture (`Awareness → Acquisition → Activation → Revenue → Retention → Referral`), ICP & buyer persona matrices, positioning & messaging hierarchies, pricing/offer engineering, competitive intelligence tear-downs (live website, ad library, funnel, and pricing analysis), and launch roadmaps.
   - **Paid Media & Performance Marketing (Google Ads, Meta Ads, TikTok Ads, LinkedIn Ads, YouTube Ads):** Multi-tier campaign architectures, keyword/audience/lookalike segmentation, budget pacing & ROAS/CAC target modeling, UTM governance, multi-angle ad copy + visual/video creative generation (automatically using the brand's top-ranked Design Arena model), A/B/multivariate creative testing matrices, and live performance sync via connected ad APIs.
   - **Organic Social, Content & Viral Distribution:** Multi-channel editorial calendars, platform-native formats (short-form video scripts + shot lists, multi-slide carousels, long-form threads, LinkedIn thought leadership, community prompts), trend-jacking workflows, and scheduled publishing via connected social APIs (approval-gated at `T2`/`T3`).
   - **SEO & GEO (Search + Generative Engine Optimization):** Live SERP & AI-citation research, intent-clustered keyword maps (with zero fabricated search volumes), pillar-and-cluster page architecture, technical SEO audits (PageSpeed + HTML/schema checks), internal-link graph optimization (hubs, supports, orphans, broken links, anchor recommendations), and entity-rich content briefs engineered to rank in both search engines and LLM answers.
   - **Email, Lifecycle & CRM Automation:** Complete lifecycle flows (lead magnet delivery, welcome series, onboarding, abandoned cart/checkout, nurture, upsell/cross-sell, renewal, win-back), behavioral segmentation rules, subject-line & body split tests, responsive HTML + plaintext templates, and real dispatch through connected Gmail, M365, IMAP/SMTP, or ESP connectors.
   - **Conversion Rate Optimization (CRO) & Landing Pages:** High-converting landing page generation (live multi-file HTML/CSS/JS or React/Tailwind rendered via Design Arena), persuasion frameworks (`PAS`, `AIDA`, `4Ps`, `StoryBrand`), friction/drop-off audits using GA4 data, and hypothesis-driven split tests.
   - **PR, Partnerships, Creator & Affiliate Ops:** Journalist/creator discovery via live web search, personalized outreach sequences, media kits, sponsorship briefs, and partner tracking workflows.
   - **Marketing Analytics, Attribution & Executive Reporting:** Cross-channel KPI dashboards (`Spend`, `Impressions`, `CTR`, `CPC`, `CPL`, `CAC`, `CVR`, `AOV`, `ROAS`, `MER`, `LTV`), anomaly detection alerts, and automated daily/weekly executive reports.

2. **Autonomous Campaign Orchestration**
   - Entering a high-level goal in `/marketing` (e.g., *"Launch a 14-day multi-channel customer acquisition campaign for Brand X"*) decomposes the objective into a dependency graph of tasks across the 22 specialist agents, injects Brand Bible rules, routes visual/HTML/copy generation to the winning Design Arena models, stages all drafts in the approval queue, executes approved actions via connected channels, and feeds live post-launch metrics back into the Brain.

---

### 9.3 Cron-Driven Self-Learning AI Engine (`/brain/learning`)

Equip Biko OS with a scheduled, continuous self-learning subsystem that scours the live internet for digital marketing shifts and synthesizes internal campaign outcomes so the OS becomes measurably smarter every week—without ever breaking guardrails or corrupting brand memory.

1. **Configurable Scheduled Learning Cron Jobs**
   - Managed in the Rollin Engine scheduler and visible at `/brain/learning` (showing cron expression, last run, next run, token/API cost, items ingested, and manual **Run Now** button):
     - **Cron 1 — Live Marketing & Platform Intelligence Crawler (e.g., every 6–12h):** Searches and extracts authoritative updates across Google Search/SEO algorithm changes, GEO/AI search ranking patterns, Meta/Google/TikTok/LinkedIn ad policy & bidding changes, email deliverability standards (DMARC/SPF/DKIM/engagement), and high-converting funnel benchmarks.
     - **Cron 2 — Brand-Scoped Competitor & Niche Radar (e.g., daily):** Monitors each brand's configured competitor URLs, product launches, messaging pivots, content frequency, and keyword movements.
     - **Cron 3 — Creative & Hook Pattern Miner (e.g., daily):** Analyzes emerging content hooks, ad structures, and landing page patterns in each brand's industry.
     - **Cron 4 — Internal Performance & Arena Feedback Loop (e.g., nightly & weekly):** Correlates Biko OS's own historical data—Design Arena win/loss rates, owner draft approvals vs. rejections, email open/reply rates, and connected analytics/ad metrics—to identify which frameworks, prompts, tones, and models actually perform best per brand.

2. **Structured Knowledge Distillation & Versioned Playbooks**
   - Raw findings are deduplicated by `content_hash`, verified with `source_url` and timestamp, and distilled into:
     - **Cited Semantic Memory:** External marketing facts stored with `source_url`, `fetched_at`, `confidence`, and `expires_at` decay so outdated tactics automatically expire rather than polluting future campaigns.
     - **Versioned Procedural Playbooks (`marketing_playbooks`):** Living, structured playbooks (e.g., `meta-ad-hooks-v4`, `seo-geo-brief-template-v3`) tracked with `version`, `parent_version`, `evidence_ids`, `win_rate`, and `status` (`active`, `proposed`, `archived`).
   - **Non-Destructive Governance & Rollback:**
     - Self-learning **never** modifies core code, RBAC rules, `T0`–`T4` risk tiers, or explicit owner memory corrections.
     - Any self-learned change to default agent prompts, Arena routing weights, or active playbooks is created as a **staged proposal** with a side-by-side diff, citation list, and one-click **Approve**, **Reject**, or **Rollback to Previous Version** controls.

---

### 9.4 Native Hermes Agent & OpenClaw Orchestration (Zero-Context-Loss Runtime Bridge)

Integrate **Nous Research Hermes Agent** and **OpenClaw** as first-class connected agent runtimes inside Biko OS (`/connections/agents` and `/brain`), enabling Biko OS to connect, run, delegate complex tasks to, share portable `SKILL.md` playbooks with, and update both runtimes **without ever overwriting, resetting, or losing context in Biko OS's existing framework, database, Brand Bibles, or Brain memory**.

1. **Strict Architectural & State Isolation (Preserving Biko OS Framework & Context)**
   - **Isolated Runtime Boundaries:** Deploy and manage Hermes Agent and OpenClaw in isolated runtime workspaces (`runtimes/hermes/` with isolated `HERMES_HOME`, and `runtimes/openclaw/` with isolated `OPENCLAW_STATE_DIR` bound strictly to loopback `127.0.0.1:18789` or an authenticated remote endpoint)—completely decoupled from Biko OS's application code, migrations, and PostgreSQL schema.
   - **Biko OS as Canonical Memory & State Authority:** Biko OS's database, Brand Bibles, tri-layer Brain memory, Connections vault, and audit log remain the **single source of truth**.
   - **Context Capsule Injection & Result Ingestion:** Whenever the Rollin Engine or Brain delegates a task to Hermes Agent or OpenClaw, Biko OS assembles a scoped **Context Capsule** (brand identity, Brand Bible constraints, relevant Brain memory citations, task objective, and scoped MCP/tool endpoints—never leaking other brands' data or raw vault master keys). Upon completion, Biko OS ingests the returned deliverables, execution trace, and learned insights back into Biko OS's persistent task record and Brain memory.

2. **Safe, Zero-Loss Runtime Updates & Snapshot Rollback**
   - Provide a managed **Update & Health Check** workflow in `/connections/agents` for both Hermes Agent (`hermes` CLI/repo/skills) and OpenClaw (`openclaw` Gateway/CLI/skills):
     1. **Pre-Update Snapshot:** Automatically archive the runtime's local state (`USER.md`, `MEMORY.md`, `AGENTS.md`, `SOUL.md`, `skills/`, config files) into a timestamped backup snapshot before pulling any update.
     2. **Isolated Upgrade Execution:** Update only the external agent runtime binary/package inside its isolated prefix—never touching Biko OS's repo files, database migrations, or environment configuration.
     3. **Post-Update Verification & Context Re-Sync:** Run runtime version/health checks, verify preserved local skills/memory files, re-push Biko OS's active Brand Context Capsule & `SKILL.md` playbooks, and roll back automatically to the pre-update snapshot if health checks fail.

3. **Bi-Directional `SKILL.md` & Protocol Interoperability**
   - **OpenClaw Gateway Adapter:** Connect via OpenClaw's typed WebSocket/HTTP Gateway protocol (using `OPENCLAW_GATEWAY_TOKEN` + device pairing/loopback security), enumerate active OpenClaw skills and sessions, dispatch `agentTurn` jobs in isolated session lanes, and stream live progress back into Biko OS's task drawer.
   - **Hermes Agent Adapter:** Connect via Hermes Agent's CLI/daemon/MCP/gateway interface, delegate long-horizon research, code execution, or multi-step workflows, and capture staged skill drafts (`~/.hermes/pending/skills/` or `SKILL.md` outputs) for owner review inside Biko OS before promotion.
   - **Portable `agentskills.io` / `SKILL.md` Sync:** Convert Biko OS procedural playbooks into standard `SKILL.md` bundles (with YAML frontmatter and security scanning for unsafe shell commands) so both Hermes Agent and OpenClaw can execute Biko OS's learned marketing playbooks while keeping all brand memory anchored in Biko OS.
   - **Governance & Audit:** Every delegation, skill sync, runtime start/stop/restart, and runtime update is assigned a risk tier (`T1` for read/delegated draft, `T2`/`T3` for external mutations or runtime upgrades) and logged in `audit_events`.

---

### 9.5 Extended Definition of Done (Items 53–60)

53. **Dashboard Search Engine Bar:** Top-bar omni-search and `/search` query a real connected Search Engine API and internal OS tables simultaneously; "Save to Brand Memory" and "Create Task" execute end-to-end with citations.
54. **Full Digital Marketer Workspace (`/marketing`):** Produces a complete, brand-scoped multi-channel campaign (funnel strategy, SEO/GEO brief, ad copy + Arena-routed creative, email flow, and landing page) wired to specialist agents with zero cross-brand leakage.
55. **Cron-Based Self-Learning Loop:** Scheduled internet learning cron runs end-to-end, ingests live digital marketing updates with source URLs into semantic memory, creates a versioned procedural playbook, and stages a prompt/routing improvement proposal without overwriting owner corrections.
56. **Playbook Diff, Approval & Rollback:** Owner inspects diffs on self-learned playbooks/proposals, approves or rejects them, and rolls back cleanly to prior versions.
57. **Hermes Agent & OpenClaw Connection & Delegation:** Connect and health-check Hermes Agent and/or OpenClaw in `/connections/agents`; delegate a task with an injected Brand Context Capsule; persist returned deliverables and trace in Biko OS.
58. **Zero-Context-Loss Runtime Update:** Run the managed update workflow on Hermes Agent / OpenClaw; verify pre-update snapshot creation, successful runtime health check, and 100% preservation of Biko OS code, DB state, Brand Bibles, Brain memory, and skills.
59. **Portable `SKILL.md` Interop & Security Scan:** Export a Biko OS procedural playbook to `SKILL.md` (and import/inspect a runtime skill with unsafe-command scanning) with full audit logging.
60. **Complete System Verification (Parts 1–9):** Clean environment startup, all migrations, unit/integration/E2E tests, and live smoke checks pass across the entire operating system with raw terminal output attached.