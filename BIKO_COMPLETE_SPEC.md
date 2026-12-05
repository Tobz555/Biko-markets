# Biko Expert Marketing OS: complete specification

**Status: specification only. Nothing in this file is built or tested yet.**
Every part of the master brief is mapped here to your existing code, with the design, data model, interfaces, acceptance tests and phase plan needed to build it. Items marked **EXISTS** are in your repository today (per the Phase 0 audit). Items marked **NEW** must be written. Items marked **FIX** exist but are broken or incomplete.

Companion files: `docs/PHASE0_AUDIT.md` (evidence for every claim about the current code).

---

## 0. Status by brief part

| Part | Title | Status today | Phase |
|---|---|---|---|
| 1 | Understand the existing project | Done (audit) | 0 |
| 2 | Core product: 15 connected layers | Partly EXISTS, mostly NEW | 1–7 |
| 3 | Task taxonomy (138 baseline) | NEW. The 138-task file is not in the repo. | 1 |
| 4 | Daily Work Desk and task state machine | NEW (nothing equivalent exists) | 1 |
| 5 | Telegram content intelligence | FIX. Documents are not read. | 2 |
| 6 | Brand intelligence | EXISTS (brands, brand kit, retrieval). FIX: enforce brand isolation. | 3 |
| 7 | SEO and GEO intelligence | NEW | 4 |
| 8 | Ten competitor tools | NEW (partial overlap with `scrape.js`) | 5 |
| 9 | Five client deliverables | Partly EXISTS (content, calendar, metrics) | 3, 6 |
| 10 | 22 specialist agents | `agent.js` EXISTS as one agent. 21 NEW. | 3, 5 |
| 11 | Connectors and integrations | FIX. Publish adapters EXIST for some platforms. Registry NEW. | 5 |
| 12 | Automation and governance | Partly EXISTS (scheduler, publish gate, kill switch). Rest NEW. | 1, 5, 6 |
| 13 | User interface | Pages EXIST. Navigation and Today's Work NEW. | 1, 7 |
| 14 | Technical implementation rules | Applies to all phases | all |
| 15 | 22 acceptance criteria | Specified in §22. Not run. | all |
| 16 | Final delivery | Phase-by-phase, §24 | all |

**Test status: 0 of 22 acceptance criteria pass.** Dependencies could not be installed in the build sandbox, so no test has been executed.

---

## 1. Assumptions and open decisions

| # | Decision | Default assumed in this spec | Your answer needed |
|---|---|---|---|
| D1 | System of record | **Python backend** (`backend/`, SQLite, FastAPI, pytest). Node `api/` becomes the static frontend's API only until Phase 6, then is retired. | Yes / no |
| D2 | Database | SQLite with FTS5 locally; Postgres optional later | Yes / no |
| D3 | Remove third-party beacon and session recorder from `index.html` | Remove | Yes / no |
| D4 | Task taxonomy source | Your 138-task file, if it exists. Otherwise written from §5 schema. | Send file or confirm |
| D5 | Telegram runtime | Long polling from the Python bot container (`telegram_bot.py`). Documents downloaded via `getFile`, which Telegram caps at 20 MB on the cloud Bot API. | Confirm, or provide a local Bot API server for larger files |
| D6 | Model providers | Ollama (local) first; Gemini, Groq, OpenRouter as optional; mock for tests | Confirm keys to use |
| D7 | Publishing | Off by default. Every publish needs an approved record and the emergency stop disengaged. | Confirm |

---

## 2. Current code mapped to the brief

| Existing module | Role today | Decision |
|---|---|---|
| `backend/app/telegram_bot.py` | Long-polling bot, commands only | **FIX**: add file download, extraction, brand selection (§9) |
| `api/telegram-webhook.js` | Webhook that stores inbox rows, no file read | **Retire** after D1 is confirmed; port any useful logic |
| `api/telegram-ui.js` | Telegram UI helpers | Retire with the webhook |
| `backend/app/content_service*.py`, `content*.py`, `generators.py` | Content generation | **FIX**: split into `deliverables/` (§11). Remove unimplemented claims (Whisper, FFmpeg, Piper strings). |
| `backend/app/scheduler.py` | APScheduler jobs | **EXISTS**. Extend to the job queue (§7.4). |
| `backend/app/playbooks.py` | FTS5 retrieval over `knowledge/` | **EXISTS**. Reuse for brand memory retrieval (§10). |
| `backend/app/evolution.py`, `experiments.py`, `evaluation.py` | Campaign versions, experiments | **EXISTS**. Keep. Wire into Phase 6 campaigns. |
| `backend/app/roles.py`, `security.py`, `governance.py` | Roles and gate | **EXISTS**. Extend with tiers T0–T4 (§17). |
| `backend/app/ops.py`, `ops_api.py`, `backup.py` | Operations | **EXISTS**. Keep. |
| `backend/app/integrations.py`, `registry.py` | Integration list | **FIX**: replace with connector registry (§16). |
| `api/publish.js`, `api/publishers.js` | Fan-out publishing with receipts | **EXISTS**. Move into Python connector layer (Phase 5). |
| `api/scrape.js` | Web scraping | **EXISTS**. Replace with safe URL fetcher (§9.4). |
| `api/day-plan.js`, `src/components/DayPlan.tsx` | Tick-list day plan | **FIX**: becomes the Work Desk data source (§8) |
| `src/pages/*.tsx` | 17 pages | **FIX**: navigation to brief's 19 items (§19) |
| `index.html` | Page shell with beacon and recorder | **FIX** per D3 |

---

## 3. Target architecture

```
                 ┌──────────────────────────────────────────────┐
  Telegram ────► │ bot container (polling)                      │
  (files, URLs,  │   receive → download (getFile) → extract     │
   commands)     │   → store source → ask brand → enqueue job   │
                 └───────────────┬──────────────────────────────┘
                                 │ HTTP (internal token)
                 ┌───────────────▼──────────────────────────────┐
  Browser ─────► │ app container: FastAPI                       │
  (React)        │   /api/work/today  /api/tasks  /api/brands   │
                 │   /api/sources  /api/seo  /api/competitors   │
                 │   /api/connectors  /api/approvals  /api/audit│
                 └───────┬───────────────────────┬──────────────┘
                         │                       │
            ┌────────────▼──────┐     ┌──────────▼───────────┐
            │ SQLite (WAL, FTS5)│     │ worker container      │
            │ shared volume     │◄────│ job queue, retries,   │
            └───────────────────┘     │ timeouts, idempotency │
                                      │ → agents → providers  │
                                      │ → connectors          │
                                      └───────────────────────┘
```

Rules:
- Only the **worker** calls external services and LLMs. The API only enqueues and reads.
- Only the **worker** writes deliverables. The UI and bot never write deliverable content directly.
- Every external call goes through a **connector** (§16) and every model call through a **provider** (§18).

---

## 4. Data model

All tables carry `id`, `created_at`, `updated_at`, and `brand_id` where brand-scoped. Every brand-scoped query must filter on `brand_id` (enforced in the repository layer and tested, §22 criterion 12).

| Table | Key columns | Purpose |
|---|---|---|
| `brands` | name, slug, status, default_channel_set | Brand records. Existing table: extend. |
| `brand_profiles` | brand_id, section, body_json, source_id, verified (bool) | Brand Bible sections: positioning, audience, products, tone, pillars, visual identity, colours, typography, logo rules, CTAs, hashtags, SEO keywords, restrictions, verified facts |
| `sources` | id, brand_id, kind (`telegram_file`, `url`, `text`, `audio`, `video`, `image`), origin, file_name, mime, size_bytes, sha256, received_at, status | Raw intake. The sha256 prevents duplicate processing. |
| `extractions` | id, source_id, method (`pdf_text`, `ocr`, `transcript`, `url_text`, `docx`…), text, page_count, confidence, error_code, error_message | What was read, and how. A failed extraction stores the error, never empty text. |
| `analyses` | id, source_id, brand_id, json (subject, audience, claims, dates, offers, channels…) | Output of the Understand step |
| `tasks` | id, brand_id, template_id, title, objective, state, priority, due_at, assigned_agent, inputs_json, acceptance_json, idempotency_key (unique), version | Task instances |
| `task_templates` | id, discipline, name, spec_json (§5 schema), version | The taxonomy |
| `task_events` | id, task_id, from_state, to_state, actor, reason, created_at | State history. Append-only. |
| `task_runs` | id, task_id, attempt, status, started_at, ended_at, provider, model, input_hash, output_ref, error_code | One row per execution attempt |
| `deliverables` | id, task_id, kind, format (`md`,`docx`,`json`,`csv`), path, sha256, qc_status, created_at | Saved outputs |
| `approvals` | id, subject_type, subject_id, tier, requested_by, decided_by, decision, reason, decided_at | Human decisions |
| `audit_events` | id, actor, surface (`web`, `telegram_bot`, `worker`, `api`), action, subject_type, subject_id, payload_json, at | Immutable (no UPDATE or DELETE in code) |
| `jobs` | id, type, payload_json, status, attempts, run_after, lease_until, idempotency_key (unique), last_error | The queue |
| `connectors` | id, kind, status, last_checked_at, last_ok_at, rate_limit_json, scopes_json, error_code | §16 |
| `connector_checks` | id, connector_id, at, ok, latency_ms, detail | Health history |
| `keywords` | id, brand_id, term, source, country, language, collected_at, volume, difficulty, confidence, intent | Volume and difficulty are NULL unless a real source provides them (§12.1) |
| `keyword_clusters` | id, brand_id, intent, primary_keyword_id | §12.3 |
| `site_pages` | id, brand_id, url, title, h1, meta_description, status_code, inbound_internal, outbound_internal, cluster_id, role (`hub`,`support`,`orphan`) | §12.5 |
| `internal_links` | id, brand_id, from_url, to_url, anchor, ok | §12.5 |
| `competitor_findings` | id, competitor_id, tool, source_url, retrieved_at, content, evidence_json, confidence, limitations | §13. Required fields are NOT NULL. |
| `schedules` | id, job_type, cron, enabled, last_run_at | Scheduled work |
| `budgets` | id, brand_id, scope, limit_amount, spent_amount, period | §17.4 |
| `kill_switch` | id (singleton), engaged, reason, engaged_by, engaged_at | §17.5 |

Migrations: Alembic, one revision per phase. No schema change without a migration file.

---

## 5. Task taxonomy

### 5.1 Disciplines (the brief's 12)

1 Marketing strategy and business planning · 2 Audience and market research · 3 Brand strategy and positioning · 4 SEO, local SEO and GEO · 5 Content marketing and editorial · 6 Social media and community management · 7 Paid advertising and performance marketing · 8 Email marketing, CRM and lifecycle · 9 Website management, CRO and ecommerce · 10 Analytics, measurement and experimentation · 11 Creative production and asset management · 12 Marketing operations, partnerships and sales enablement.

### 5.2 Required fields per task (validated on load; a task missing any field is rejected)

```json
{
  "id": "SEO-014",
  "discipline": 4,
  "name": "Build keyword-to-page map for one service area",
  "description": "…operational steps…",
  "expected_result": "A table of clusters, each mapped to one primary URL",
  "required_inputs": ["brand_id", "seed_keywords", "site_pages"],
  "required_tools": ["keyword_source", "site_crawler"],
  "agent": "seo_specialist",
  "dependencies": ["SEO-003"],
  "algorithm": ["load inputs", "cluster by intent", "assign one primary page per cluster", "flag conflicts"],
  "trigger": {"type": "manual" | "daily" | "weekly" | "monthly" | "event", "event": null},
  "priority": "P1",
  "risk_tier": "T1",
  "approval_required": false,
  "output_format": "docx",
  "qc_criteria": ["every cluster has one primary URL", "no keyword appears in two clusters"],
  "completion_conditions": ["qc_criteria all pass", "deliverable saved"]
}
```

### 5.3 Rules
- Task IDs are stable. Renaming a task keeps its ID.
- A task with no acceptance criteria cannot be created.
- Duplicates (same name and same algorithm) are merged before loading.
- The 138 tasks come from your file. If you do not send it, this spec does not invent them; Phase 1 loads whatever file is provided and reports the count.

### 5.4 Example entries (illustrative only, not the library)

| Discipline | Example task | Agent | Risk |
|---|---|---|---|
| Content | Turn one source into a 25-item channel pack | copywriter | T1 |
| SEO | Build keyword-to-page map | seo_specialist | T1 |
| Paid | Propose a budget shift | performance_specialist | T3 (approval) |
| Analytics | Produce weekly KPI report from connected data | data_analyst | T0 |
| Web | Publish a page change to production | web_manager | T4 (disabled by default) |

---

## 6. Task lifecycle

### 6.1 States

`Queued → Ready → Running → Draft Ready → Awaiting Approval → Executing → Verifying → Completed`

Side states: `Blocked`, `Failed`, `Rejected`, `Cancelled`, `Retry` (a Failed task returned to Queued with attempt+1).

### 6.2 Transitions

| From | To | Condition |
|---|---|---|
| Queued | Ready | All dependencies Completed and inputs present |
| Queued | Blocked | A dependency is Failed or Rejected, or a required input is missing |
| Ready | Running | Worker leases the job |
| Running | Draft Ready | Agent returned output that passes schema validation |
| Running | Failed | Timeout, provider error after retries, or schema failure |
| Draft Ready | Awaiting Approval | Tier T2 or higher |
| Draft Ready | Verifying | Tier T0 or T1 (no approval step needed) |
| Awaiting Approval | Executing | Human approves |
| Awaiting Approval | Rejected | Human rejects (reason required) |
| Executing | Verifying | External action returned success |
| Executing | Failed | External action failed (never marked complete) |
| Verifying | Completed | **All qc_criteria pass**, not just because output exists |
| Verifying | Draft Ready | A criterion failed; agent re-runs with the failure as input (max 2) |
| Failed | Queued (Retry) | Retry count below limit and error is retryable |
| Any non-terminal | Cancelled | Human cancels |

### 6.3 Invariants (each has a test)
1. A task reaches Completed only from Verifying, and only if every QC criterion is recorded as passed.
2. Reaching Draft Ready never sets Completed.
3. Every transition writes one `task_events` row in the same database transaction.
4. Executing cannot start without an Approved approval row when the tier requires one.
5. A Failed external action is never recorded as Completed.

---

## 7. Orchestration engine

### 7.1 The 12 steps (brief Part 4)

1. Identify the task (load by ID, verify it exists and is not terminal).
2. Load the brand (`brand_id` from the task; no other brand's data is read).
3. Check dependencies (all Completed, or stop in Blocked).
4. Retrieve information (brand profile sections, source extractions, playbooks; all filtered by `brand_id`).
5. Select the specialist (from `agent` in the template; fallback `marketing_director`).
6. Determine tools (from `required_tools`; a tool with no active connector is marked unavailable, not simulated).
7. Execute (call the provider through the agent, with a timeout).
8. Validate output (JSON schema for the agent; QC criteria evaluated).
9. Request approval where tier requires it.
10. Execute approved external actions (connector call, idempotent).
11. Verify the result (re-read the external state, or check the deliverable exists and hashes).
12. Save deliverable and update task (`deliverables`, `task_events`, `audit_events`).

### 7.2 Retries, timeouts, idempotency
- **Timeout:** each provider call 60 s by default (`MODEL_TIMEOUT_MS`); the job lease is 5 min, renewed while running.
- **Retries:** transient errors (429, 5xx, network) retry with exponential backoff: 2 s, 8 s, 30 s; maximum 3 attempts. Auth errors (401, 403) never retry, and mark the connector failed.
- **Idempotency:** every job and every external action has a key (`task_id + step + input_hash`). A repeated key returns the stored result and performs no second external action.
- **Errors:** every exception is logged with `error_code`, and the task is moved to Failed with the message. No silent catch.

### 7.3 Dry run
A global and per-task dry-run flag. In dry run, steps 1–8 run normally, step 10 writes a `would_have_executed` audit row instead of calling the connector, and the task ends in Verifying with `dry_run=true`. It can never reach Completed on an external action.

### 7.4 Queue
The existing APScheduler stays for cron-style schedules. A database-backed queue (`jobs` table) handles everything else: lease with `UPDATE … WHERE lease_until < now RETURNING`, so two workers cannot take the same job.

---

## 8. Daily Work Desk (brief Part 4)

### 8.1 Generation (idempotent)
Key: `(brand_id, date, template_id, source_key)`. Re-running for the same date inserts nothing new (criterion 4).

Inputs and rule sources:

| Input | Rule |
|---|---|
| Daily responsibilities | Templates with `trigger.type = daily` |
| Weekly | `trigger.type = weekly`, due on the configured weekday |
| Monthly | `trigger.type = monthly`, due on day 1 |
| Active campaigns | Campaign versions in `active` state |
| Brand priorities | `brands.priority` (1–5) |
| Upcoming deadlines | Tasks with `due_at` within 3 days |
| Outstanding tasks | Tasks in Queued, Ready, Failed (retryable) from earlier dates |
| Performance problems | `metrics` below target threshold |
| New content received | `sources` with status `extracted` and no task yet |
| Research opportunities | Competitor findings with `confidence >= 0.6` and unread |
| Scheduled reporting | Report tasks whose period closed |
| Pending approvals | `approvals` with `decision = pending` |

Priority score (deterministic, so it can be argued with):

```
score = 40·deadline_urgency + 25·brand_priority + 15·dependency_unblocks
      + 10·performance_severity + 10·age_in_days (capped at 10)
```

- `deadline_urgency`: 1.0 if due today or overdue, 0.6 if within 3 days, else 0.2.
- `brand_priority`: `brands.priority / 5`.
- `dependency_unblocks`: 1.0 if this task unblocks another, else 0.
- `performance_severity`: 0 to 1 from the metric gap.

Tasks are sorted by score. Ties break by `created_at`.

### 8.2 Route and API
- Web: `/work` opens **today's desk directly**. `/work?date=YYYY-MM-DD` opens a specific day.
- API: `GET /api/work/today?date=` returns that date's tasks with the fields the brief lists: name, brand, agent, objective, priority, deadline, status, required inputs, dependencies, expected deliverable, and whether the Execute button is enabled.
- Criterion 5: the Today's Work button opens the correct date, verified in a browser test.

### 8.3 Task workspace (`/work/:taskId`)
Sections in order: task brief · brand context · relevant sources · research and evidence · assigned agent · execution instructions · live progress (SSE from `task_events`) · generated deliverables · quality checks (each QC criterion with pass/fail) · approval controls · execution history.

- **Execute** enqueues a job and returns immediately. It never marks the task complete. The page shows the live state.
- Criterion 6: a task can be opened and executed, and its state changes in the database.
- Criterion 8: a provider failure leaves the task in Failed, and the UI shows the error.

---

## 9. Telegram content intelligence (brief Part 5)

### 9.1 Pipeline
`Receive → Extract → Understand → Ask brand → Apply brand → Create → Deliver`

### 9.2 Receive
- Accept: text, caption, URL, photo, document, audio, voice, video, video note.
- Reject with a clear message: stickers, polls, contacts, locations.
- Download with `getFile`. The cloud Bot API limits downloads to 20 MB. A larger file gets this reply: "This file is over Telegram's 20 MB bot limit. Send a shorter clip, a compressed copy, or a link."
- Compute sha256. If the same hash exists, reuse the existing extraction (no reprocessing).

### 9.3 Extract, by format

| Format | Method | Library | Failure message when it cannot read |
|---|---|---|---|
| PDF (text) | Text layer | `pypdf` (or `pdfplumber`) | "This PDF has no text layer. Send a scan (image) or the text." |
| PDF (scanned) | OCR per page | `pdf2image` + Tesseract | "OCR is not installed on this server (tesseract missing)." |
| DOCX | Paragraphs and tables | `python-docx` | "This Word file could not be opened: {error}." |
| XLSX | Every sheet as CSV-like text | `openpyxl` | "Sheet '{name}' is password protected." |
| PPTX | Slide text and notes | `python-pptx` | "This presentation could not be opened: {error}." |
| CSV, TXT, MD | Decode as UTF-8 (fallback latin-1) | stdlib | — |
| Image | OCR | Tesseract via `pytesseract` | "No text found in this image. Image understanding is not configured." |
| Audio, voice | Speech to text | `faster-whisper` (local) | "Transcription model not installed. Set WHISPER_MODEL." |
| Video | Audio extracted with ffmpeg, then as audio | `ffmpeg` binary | "ffmpeg is not installed on this server." |
| URL | Safe fetch then main-content extraction | `httpx` + `trafilatura` | See §9.4 |
| Unknown | — | — | "I don't know how to read .{ext} files yet. Send PDF, DOCX, PPTX, XLSX, text, image, audio or video." |

Rules:
- Every extraction stores `method`. A transcript is labelled `transcript`. Visual analysis is labelled `visual` and is only produced if an image model is configured.
- An extraction with empty text is an error, not a success.
- Never claim a file was read when extraction failed. The bot reports the exact `error_code`.

### 9.4 URL safety
- Only `http` and `https`.
- Resolve the host, then refuse private, loopback, link-local and multicast addresses (checked after redirects too).
- Maximum 5 redirects, 15 s timeout, 5 MB body.
- Respect `robots.txt` (use `urllib.robotparser`). A disallowed URL is reported, not fetched.
- No cookies, no login, no CAPTCHA or paywall bypass. A blocked page is recorded as blocked.

### 9.5 Understand
The analysis agent returns JSON that must match this schema: main subject, important information, marketing objective, target audience, products and services, offers, facts and claims (each with the `extraction` span it came from), important dates, brand references, content opportunities, relevant channels. Any claim with no source span is labelled **unverified**.

### 9.6 Ask for the brand
After a successful extraction, the bot sends:

> Which brand should I apply this content to?

With an inline keyboard of the registered brands, plus **Add new brand**. Selection is stored on the source row. A source with no brand is not processed further.

### 9.7 Apply brand
- Loads only that brand's profile (§10).
- Missing sections are listed in the output under **Assumptions**, and the bot asks for them.
- Two brands are never mixed: the prompt includes only one brand's profile, and the test in §22.12 checks this.

### 9.8 Create
The full output list is the 25 items in the brief. Only the channels relevant to the brand and objective are produced; the output states which channels were excluded and why. The carousel has exact copy for every slide. Video scripts include scene direction, voiceover and on-screen text.

### 9.9 Deliver
- Under about 3,500 characters: a Telegram message.
- Longer: a `.docx` file (generated with `python-docx`) sent as a document, plus a short summary message.
- Everything is also saved: `sources`, `extractions`, `analyses`, `deliverables`, and the status of the source.

### 9.10 Conversation state
Per chat: `awaiting_brand(source_id)`, `awaiting_assumption(source_id, field)`. A new message while one of these is pending is treated as the answer; `/cancel` clears it.

---

## 10. Brand intelligence (brief Part 6)

### 10.1 Profile
One row per section in `brand_profiles`. Sections: positioning, audience (segments with motivations and objections), products and services (catalogue with price and status), tone of voice, messaging pillars, approved messaging, visual identity, colours (hex), typography, logo rules, preferred CTAs, hashtags, SEO keywords, restrictions, verified facts (each with a source), competitor list, previous campaigns, content history, performance history.

### 10.2 Upload
A Brand Bible file arrives through §9 and is extracted. The brand analysis agent maps the text to sections. Mapped sections are stored with `verified = false` until a human confirms them. Verified facts are the only facts content may state as fact.

### 10.3 Retrieval
`get_brand_context(brand_id, task_type)` returns only that brand's sections relevant to the task, plus the top playbook passages from the existing FTS5 index. The function signature has no way to pass two brand IDs. Criterion 12 is tested by creating two brands with distinct sentinel phrases and asserting neither appears in the other's output.

---

## 11. Content production (brief Part 6 step 6 and Part 9)

### 11.1 The 25 outputs
Source analysis · marketing strategy · campaign angle · target audience · content objective · main message · social captions (per channel) · hook options (at least 5) · Instagram carousel (exact copy per slide) · Facebook adaptation · LinkedIn adaptation · TikTok adaptation · X adaptation · short-form video scripts · scene-by-scene direction · voiceover · on-screen text · image-generation prompts · graphic design direction · SEO titles and descriptions · keywords · hashtags · CTA · publishing checklist · repurposing opportunities.

### 11.2 QC criteria (applied to every content deliverable)
- Every claim in the copy traces to a verified fact or is marked as an assumption.
- No brand name other than the selected brand appears.
- Each CTA is from the brand's approved CTA list, or flagged.
- Carousel has the requested slide count, and each slide has copy.
- Video scripts have a runtime estimate and every scene has voiceover and on-screen text.
- Nothing promises results or rankings.

### 11.3 Ad and email copy, campaign briefs, reporting, calendars, audience research
Each has a fixed output schema in `deliverables/schemas/`:
- **Campaign brief:** business objective, campaign objective, audience, market insight, positioning, offer, pillars, channels, concepts, deliverables, budget assumptions, timeline, KPIs, risks.
- **Ad and email copy:** per platform, variants, headlines, descriptions, subject lines, full email bodies, CTAs, test plan.
- **Campaign report:** only from connected data. Missing data is written as "not connected", never estimated.
- **Calendar:** 30 or 90 days, each row with the 13 fields in brief Part 9.4.
- **Audience research:** segments and personas, each fact labelled `sourced` (with URL and date) or `hypothesis`.

---

## 12. SEO and GEO engine (brief Part 7)

### 12.1 Keyword discovery and storage
- Sources, in order of preference: Google Search Console queries for connected sites (real impressions and clicks); a keyword provider with an API key (metrics as returned); autocomplete suggestions (no volume); the brand's own list.
- Every keyword stores: `source`, `collected_at`, `country`, `language`, `volume`, `difficulty`, `confidence`.
- **`volume` and `difficulty` stay NULL unless the source returned them.** Tests assert that no keyword has a non-null volume with a null source.
- Modifiers from the brief (how-to, near me, cost, pricing, compare, versus, best, top, alternatives, reviews) are generated as query patterns and labelled `generated`, not `observed`.

### 12.2 Intent classification
Rule layer first (pattern matches: "how to" → informational; "near me", "in {city}" → local; "buy", "price", "cost", "pricing" → transactional or commercial; "vs", "versus", "compare", "alternatives" → commercial investigation; a brand name → navigational). An LLM labels only the keywords the rules could not place, and its label is validated against the same enum.

### 12.3 Clustering
1. Group by intent label.
2. Within a group, merge keywords whose normalised stems overlap by at least 0.5 (Jaccard on stemmed tokens).
3. When SERP data is available, merge clusters that share at least 3 of the top 10 result URLs.
4. The cluster's primary keyword is the one with the highest observed impressions, or the shortest one if none.
5. A keyword appears in exactly one cluster (tested).

### 12.4 Page architecture
Each cluster maps to one primary page. Page type from the cluster intent: guide, location, pricing, comparison, best-of list, product, service, category, landing. Two clusters that would map to the same URL are merged, or one gets a flag.

### 12.5 Internal linking
- Crawl the brand's own site (same host only, respecting robots.txt and §9.4 limits).
- Build `internal_links`.
- Hub: a page with the most inbound internal links among its cluster.
- Orphan: zero inbound internal links from other pages.
- Broken: an internal link that returns a non-2xx status.
- Weak structure: a support page with no link to its hub.
- Anchor text: flag anchors that are empty, "click here", or identical across more than 5 pages.

Output: the graph as JSON, plus a table.

### 12.6 Architecture
`Home → Hub → Supporting pages`, with each page's cluster and intent shown. Topical authority is described as coverage of a topic by linked pages, not as a score the system can prove.

### 12.7 Technical SEO and execution
Metadata checks (title length, meta description, H1 present), sitemap fetch and parse, indexation status only from Search Console, structured-data validation with a JSON-LD parser, page speed only from PageSpeed Insights API with a key. Each check records what was checked and when.

### 12.8 GEO
Recommendations only: clear answers near the top, cited sources, author and date, structured data, accurate facts, verified claims. **The system never promises rankings or AI-answer citations.** This sentence is shown in the UI next to every GEO output.

---

## 13. Competitor intelligence (brief Part 8)

Every module implements the same interface and writes the same record (§13.1). Where a source is not available to the system, the module returns `status = not_connected` with the exact setup needed. It never returns sample data.

### 13.1 Record (required fields, NOT NULL)
`competitor_id, tool, source_url, retrieved_at, content, evidence (json), confidence (0–1), limitations (text)`.

### 13.2 The ten modules

| # | Module | Permitted access | Setup needed | Limitations to record |
|---|---|---|---|---|
| 1 | Meta Ads Library | Ad Library API (access rules apply by region and topic) or the public Ad Library web pages, read only | Meta app token | Coverage varies by region and category |
| 2 | Google Ads Transparency Center | Public web pages; BigQuery export where Google provides it | Verify access per region before building | Coverage varies |
| 3 | Wayback Machine | CDX API (public) and archived pages | None | Snapshots are sporadic |
| 4 | Competitor website analysis | Safe fetch (§9.4) of public pages | None | Client-side rendered content may be missing |
| 5 | Competitor SEO analysis | Search Console is not available for competitors. Use a permitted SEO provider API. | Provider key | Estimates are provider estimates |
| 6 | Competitor keyword research | Same as 5, plus SERP snapshots from a permitted provider | Provider key | As above |
| 7 | Competitor content monitoring | Feeds (RSS) and sitemaps of public pages | None | Only what is published |
| 8 | Competitor social monitoring | Official APIs where the account owner authorises them; otherwise public pages only | Per-platform token | Private accounts are excluded |
| 9 | Backlink research | Permitted backlink provider API | Provider key | Index is provider-specific |
| 10 | Trend monitoring | Google Trends via permitted API or export; public news feeds | Provider key where needed | Trends are relative, not absolute |

Playwright is used only where a module's access method permits it, and never to pass a login, CAPTCHA or paywall. Modules that need a browser are marked and disabled by default.

---

## 14. Client deliverables (brief Part 9)

Covered in §11.3. The five are: campaign briefs, ad and email copy, campaign reporting, content calendars, audience research. Each is a `deliverables` row with a schema, a QC check, and a file in `docx`, `csv` or `json`.

---

## 15. Specialist agents (brief Part 10)

Every agent is a class with: role, scope, system prompt (in `agents/prompts/`), required context, tools, input validation (pydantic model), output schema (pydantic model), QC checks, escalation rule. Agents never call each other directly; they hand off by creating a task or a job through the engine.

| Agent | Scope | Tools | Escalates to |
|---|---|---|---|
| marketing_director | Routes tasks, resolves conflicts | Task store, brand context | Human |
| marketing_strategist | Plans, objectives | Brand context, playbooks | Director |
| market_research_analyst | Sourced research | Competitor tools, web fetch | Director |
| brand_strategist | Positioning, messaging | Brand profile | Director |
| seo_specialist | Keywords, page map | Keyword source, site crawler | Director |
| geo_specialist | AI-answer readiness | Site crawler | SEO specialist |
| content_strategist | Calendars, pillars | Brand profile, calendar | Director |
| copywriter | Copy | Brand profile, QC | Content strategist |
| social_media_manager | Platform adaptations | Connectors (publishing gated) | Director |
| community_manager | Reply drafts only (no posting) | Connectors (read) | Human for all replies |
| creative_director | Direction, briefs | Brand visual identity | Human |
| graphic_design_assistant | Design direction, image prompts | Brand visual identity | Creative director |
| video_scriptwriter | Scripts, scenes | Brand profile | Creative director |
| performance_specialist | Budget proposals | Ad connectors (read; writes need T3) | Human |
| google_ads_specialist | Google Ads proposals | Google Ads connector | Performance specialist |
| meta_ads_specialist | Meta Ads proposals | Meta connector | Performance specialist |
| email_specialist | Email copy and flows | Email connector (draft only) | Human for sends |
| crm_specialist | Lead rules, segments | CRM connector | Human |
| cro_specialist | Test plans | Analytics connector | Human |
| web_analyst | Analytics reports | GA4 connector | Data analyst |
| data_analyst | KPI tables, anomalies | Connected data only | Human |
| marketing_ops_manager | Task health, queue | Task store, audit | Human |

Agent output is a validated object. Invalid output fails the step. An agent with no connector for a required tool returns `needs_input` with the setup name.

---

## 16. Connector registry (brief Part 11)

### 16.1 Interface

```python
class Connector(Protocol):
    kind: str
    def check(self) -> ConnectorCheck: ...        # real call, read-only
    def actions(self) -> list[str]: ...           # supported actions
    def call(self, action: str, payload: dict, idempotency_key: str) -> ActionResult: ...
```

### 16.2 Status values
`not_configured` (no credentials) · `configured` (credentials present, not checked) · `healthy` (last check passed) · `degraded` (rate-limited or intermittent) · `failed` (auth or permission error) · `unavailable` (service down).

The UI shows exactly one of these per connector. A connector file's existence never sets a status above `not_configured`.

### 16.3 Registry table

| Connector | Check call | Actions | Credentials |
|---|---|---|---|
| Telegram | `getMe` | send_message, send_document, get_file | `TELEGRAM_BOT_TOKEN` |
| Google Search Console | `sites.list` | query_search_analytics, list_sitemaps | Service account JSON |
| GA4 | `properties.get` | run_report | Service account JSON |
| PageSpeed Insights | a test call | run_psi | `PAGESPEED_API_KEY` |
| Google Ads | customer list | read_metrics; create_draft (T3 to apply) | Developer token + OAuth |
| Meta Ads | `me` | read_insights; create_draft (T3 to apply) | App token |
| WordPress | `wp/v2/users/me` | create_draft_post, update_draft_post | Application password |
| LinkedIn, Facebook, Instagram, X, TikTok, YouTube | per platform | publish (T3) | Per-platform app token |
| Email provider | account check | send (T3, bulk = T4) | Provider key |
| CRM | account check | read_leads, upsert_lead (T3) | Provider key |
| Scheduling tool | account check | schedule_post (T3) | Provider key |
| GitHub | `user` | read repo (no writes) | Fine-grained token |
| Research providers | account check | search | Provider key |
| File storage | write test | put, get | Path or bucket |
| AI providers | model list | generate | Per provider (§18) |

### 16.4 Rules
- Credentials come from environment variables or a secrets file outside the repo. They are never returned by any API (the existing masked-shape behaviour is kept).
- Rate limits are read from response headers when present. Calls are throttled to the lower of the header limit and the configured limit.
- Every call writes `audit_events`. Every check writes `connector_checks`.

---

## 17. Governance (brief Part 12)

### 17.1 Tiers

| Tier | Meaning | Examples | Rule |
|---|---|---|---|
| T0 | Read-only research and retrieval | Keyword lookup, page fetch, reports from connected data | Runs automatically |
| T1 | Internal analysis and drafting | Briefs, copy drafts, audits, calendars | Runs automatically; saved as draft |
| T2 | External drafts | Draft posts, draft emails, draft ad sets in a platform draft area | Human approval before the draft is created externally |
| T3 | Publishing, budgets, customer communications, consequential mutations | Publish, change budget, send email | Human approval, with a second confirmation |
| T4 | High-risk or irreversible | Production website edits, bulk messages, spend above cap, deletion | **Disabled by default.** Requires a config flag and two approvals. |

### 17.2 Approval gate (enforced in code, not the UI)
- Every external write calls `require_approval(subject, tier)`. Without an approved row, it raises and writes an audit event with `outcome = blocked`.
- Approval rows are created only by an authenticated human action on web or Telegram, and the actor is recorded.
- Criterion 21 is tested by calling the connector directly without approval and asserting it is refused.

### 17.3 Rollback
Where the platform supports it (draft deletion, post unpublish, budget restore to the previous value), the engine stores the prior state before the write and offers rollback. Where it does not (sent email), the system says so before the approval is requested.

### 17.4 Budgets
Per brand and per period. Any action that would exceed the limit is blocked at the gate, not after the spend.

### 17.5 Kill switch
A singleton row. When engaged: no new jobs are leased, no external write runs, and in-flight external writes finish but no retries run. Engaging it requires typing `KILL ACKNOWLEDGE` (web) or the same phrase in the bot. Disengaging requires one approval.

### 17.6 Error notifications
A failed job of tier T2 or above, or any connector moving to `failed`, sends a Telegram message to the configured chat IDs.

---

## 18. Provider abstraction (brief Part 14)

```python
class LLMProvider(Protocol):
    name: str
    def generate(self, request: GenRequest) -> GenResult: ...   # GenResult includes model, tokens, latency
    def health(self) -> ProviderHealth: ...
```

Implementations: `MockProvider` (deterministic, used in tests, the only one allowed in CI), `OllamaProvider`, `GeminiProvider`, `GroqProvider`, `OpenRouterProvider`. Selection order from config. A provider failing with 401/402/403 is marked down until reset, as `MODEL_SETUP.md` already describes.

Extraction and transcription use the same pattern: `Extractor`, `Transcriber`, `OCREngine`, each with a fake for tests.

---

## 19. User interface (brief Part 13)

### 19.1 Design tokens
Dark by default. Background near-black (`#0b0d10`), text high contrast (`#e8ecf1`), primary actions blue (`#3b82f6`), success green (`#22c55e`), approval amber (`#f59e0b`), risk red (`#ef4444`). Typography from the existing IBM Plex stack already in `index.html`. Layout works at phone width with no horizontal scroll.

### 19.2 Navigation (the brief's 19 items)

| Brief item | Route | Existing page | Action |
|---|---|---|---|
| 1 Overview | `/` | `Overview.tsx` | Rebuild around Today's Work |
| 2 Today's Work | `/work` | none (DayPlan component) | **NEW**. Opens the desk directly. |
| 3 Task Library | `/tasks` | none | NEW. Lists the 138 with filters. |
| 4 AI Agents | `/agents` | `Control.tsx` / `Blueprint.tsx` | Show agent health and queue |
| 5 Brands | `/brands` | `Brands.tsx` | Onboarding and Bible upload |
| 6 Content Studio | `/studio` | `Studio.tsx` | Source → output view |
| 7 Content Calendar | `/calendar` | `Calendar.tsx` | Keep; add 30/90-day views |
| 8 SEO Intelligence | `/seo` | none | NEW |
| 9 Competitor Intelligence | `/competitors` | none | NEW |
| 10 Campaigns | `/campaigns` | `Strategy.tsx`, `Evolution.tsx` | Map to campaign versions |
| 11 Paid Media | `/paid` | none | NEW (read first) |
| 12 Social Media | `/social` | `Queue.tsx`, `Schedules.tsx` | Publishing queue |
| 13 CRM and Leads | `/crm` | none | NEW |
| 14 Analytics | `/analytics` | `Metrics.tsx`, `Learning.tsx` | Keep |
| 15 Reports | `/reports` | none | NEW |
| 16 Integrations | `/integrations` | `Connections.tsx` | Connector registry view |
| 17 Approvals | `/approvals` | `Inbox.tsx` | Approval queue |
| 18 Automation | `/automation` | `Schedules.tsx`, `Ops` | Jobs and schedules |
| 19 Settings | `/settings` | `Settings.tsx` | Keep |

Every navigation item must render and every button must do something. Items with no backing work yet show their real status (for example "Connector not configured") and are not clickable as if working.

### 19.3 Responsive
Desktop: sidebar and content. Mobile: bottom tabs for Today, Approvals, Inbox, Brands, More.

---

## 20. API routes (new or changed)

| Method | Path | Purpose |
|---|---|---|
| GET | `/api/work/today?date=` | Today's desk (§8) |
| GET | `/api/tasks?brand_id=&state=` | Task list |
| GET | `/api/tasks/{id}` | Task detail |
| POST | `/api/tasks/{id}/execute` | Enqueue (returns job id) |
| POST | `/api/tasks/{id}/cancel` | Cancel |
| POST | `/api/tasks/{id}/retry` | Retry Failed |
| GET | `/api/tasks/{id}/events` | State history (also SSE at `/stream`) |
| POST | `/api/approvals/{id}/decide` | Approve or reject (reason required for reject) |
| GET | `/api/brands`, `POST /api/brands`, `PATCH /api/brands/{id}` | Brands |
| POST | `/api/brands/{id}/bible` | Upload Bible |
| GET | `/api/sources`, `GET /api/sources/{id}` | Intake |
| POST | `/api/seo/keywords/import` | Keyword import (CSV or source) |
| POST | `/api/seo/cluster` | Cluster keywords (job) |
| POST | `/api/seo/site/crawl` | Crawl own site (job) |
| GET | `/api/seo/architecture?brand_id=` | Page map and link graph |
| POST | `/api/competitors/{tool}/run` | Run one competitor module (job) |
| GET | `/api/connectors` | Registry with status |
| POST | `/api/connectors/{id}/check` | Health check |
| POST | `/api/kill-switch` | Engage or disengage |
| GET | `/api/audit?subject=&from=&to=` | Audit log |

Every request and response body is validated by pydantic. Errors use one shape: `{error_code, message, details}`.

---

## 21. Configuration template

`.env.example` (to be extended; no real values):

```
# Core
DATABASE_URL=sqlite:////srv/data/marketing_os.db
DRY_RUN=true
KILL_SWITCH_ENGAGED=false
ALLOWED_CHAT_IDS=

# Models (set at most what you use)
DEFAULT_LLM_PROVIDER=mock
OLLAMA_BASE_URL=http://ollama:11434
OLLAMA_MODEL=llama3.1:8b
GEMINI_API_KEY=
GROQ_API_KEY=
OPENROUTER_API_KEY=
MODEL_TIMEOUT_MS=60000

# Telegram
TELEGRAM_BOT_TOKEN=
TELEGRAM_ALLOWED_CHAT_IDS=
TELEGRAM_MAX_DOWNLOAD_MB=20

# Extraction
WHISPER_MODEL=base
TESSERACT_CMD=tesseract
FFMPEG_CMD=ffmpeg
URL_FETCH_MAX_BYTES=5242880
URL_FETCH_TIMEOUT_S=15

# Connectors (leave empty = not configured)
GSC_SERVICE_ACCOUNT_JSON_PATH=
GA4_PROPERTY_ID=
PAGESPEED_API_KEY=
META_APP_TOKEN=
GOOGLE_ADS_DEVELOPER_TOKEN=
WORDPRESS_SITE_URL=
WORDPRESS_APP_PASSWORD=
```

Rules: no secret in the repo, the image, or any log line. `.env` stays in `.gitignore`.

---

## 22. Testing plan and acceptance criteria (brief Part 15)

### 22.1 Test layers
- **Unit:** state machine transitions, priority score, intent rules, URL safety, extractor errors. Target: every module in §4–§18.
- **Integration:** database migrations, queue leases, idempotent daily generation, approval gate with a fake connector.
- **End-to-end:** a Telegram-shaped update fed to the bot handler with a fake `getFile`; a browser test of Today's Work.
- **CI** runs with `DEFAULT_LLM_PROVIDER=mock` and no network.

### 22.2 Acceptance criteria

| # | Criterion | Test file (planned) | Method |
|---|---|---|---|
| 1 | Application starts | `tests/test_startup.py` | Boot app, GET `/healthz` = 200 |
| 2 | Migrations run | `tests/test_migrations.py` | Alembic upgrade head on empty DB |
| 3 | Daily task board loads | `tests/test_work_today.py` | GET `/api/work/today` = 200 with a list |
| 4 | Daily generation is idempotent | `tests/test_work_idempotent.py` | Run twice, row count unchanged |
| 5 | Today's Work opens the correct date | `e2e/work.spec.ts` (Playwright) | Click button, assert URL and heading date |
| 6 | Task can be opened and executed | `tests/test_execute.py` | Execute → job → state changes |
| 7 | Generated output is persisted | `tests/test_deliverables.py` | Row and file exist with sha256 |
| 8 | Failed execution is not Completed | `tests/test_failure_state.py` | Provider raises → state Failed, not Completed |
| 9 | Telegram receives a document | `tests/test_telegram_intake.py` | Fake update with `document` → source row |
| 10 | Telegram downloads and extracts | `tests/test_extractors.py` | Real DOCX and PDF fixtures → non-empty text |
| 11 | Biko asks which brand | `tests/test_telegram_brand_prompt.py` | Bot reply contains the question and brand buttons |
| 12 | Selected brand profile is retrieved, and brands never mix | `tests/test_brand_isolation.py` | Sentinel phrase test (§10.3) |
| 13 | Brand-specific content is generated | `tests/test_content_brand.py` | Output contains brand facts, not others |
| 14 | Full carousel copy | `tests/test_carousel.py` | Slide count matches request; every slide has copy |
| 15 | Full video scripts | `tests/test_video_script.py` | Every scene has voiceover and on-screen text |
| 16 | Long content delivered as document | `tests/test_long_delivery.py` | Over threshold → `.docx` sent |
| 17 | 138-task library loads | `tests/test_taxonomy.py` | Count = file count; required fields present |
| 18 | Keyword clustering works | `tests/test_seo_cluster.py` | Each keyword in exactly one cluster; volume NULL with no source |
| 19 | Page architecture and link graph | `tests/test_seo_graph.py` | Hub, orphan and broken detection on fixture site |
| 20 | Connector health is accurate | `tests/test_connectors.py` | No credentials → `not_configured`; failing fake → `failed` |
| 21 | Approval blocks unauthorised action | `tests/test_gate.py` | Direct connector call without approval refused |
| 22 | Audit records attempts | `tests/test_audit.py` | Blocked and successful attempts both logged |

### 22.3 Rule
A criterion is marked passed only with the command output attached to the phase report. Until then it is marked **not run**.

---

## 23. Install, run, deploy, test

### 23.1 Local (Python, the chosen system of record)
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
cp .env.example .env
python -m app.seed
uvicorn app.main:app --reload          # http://localhost:8000
python -m app.telegram_bot             # second terminal, needs TELEGRAM_BOT_TOKEN
pytest                                 # test suite
```

System tools for §9.3 (install on the host or in the image): `tesseract-ocr`, `ffmpeg`, and for scanned PDFs `poppler-utils`.

### 23.2 Frontend
```bash
npm ci
npm run dev
npm run build      # tsc -b && vite build
npm run lint
```

### 23.3 Docker
```bash
docker compose up app                      # mock provider, offline
docker compose --profile ai up             # adds Ollama
docker compose --profile bot up            # adds Telegram bot
docker compose --profile test run --rm tests
```

### 23.4 Telegram setup
1. Create a bot with @BotFather and copy the token.
2. Set `TELEGRAM_BOT_TOKEN` in `.env`.
3. Set `TELEGRAM_ALLOWED_CHAT_IDS` to your chat ID. Messages from other chats are ignored.
4. Start the bot container. Send a PDF. Expect the brand question.

### 23.5 Deployment
Single host with Docker Compose is the supported path. Vercel hosts only the static frontend if you keep it, and it cannot run the bot or the worker. Back up the `marketing-os-data` volume (the existing `backup.py` does this).

---

## 24. Phase plan and exit criteria

| Phase | Build | Exit criteria (tests that must pass) | Needs from you |
|---|---|---|---|
| 0 | Audit (done). Baseline install and test run | Baseline results recorded | Run install and tests on a networked machine |
| 1 | Migrations for §4. Taxonomy loader. Task state machine. Daily desk generation. Work route. Execute path with mock provider. Audit log. Kill switch. Dry run | Criteria 1–8, 17, 22 | Taxonomy file (or confirm §5 schema) |
| 2 | Telegram intake: getFile, extractors (§9.3), URL fetch (§9.4), brand prompt, source storage | Criteria 9–11 | Bot token, test chat |
| 3 | Brand profiles and Bible upload, brand retrieval, content deliverables (25 outputs), long delivery as docx | Criteria 12–16 | Brand Bible files |
| 4 | Keyword import, intent, clustering, page architecture, site crawl, link graph | Criteria 18–19 | Search Console access or a keyword source |
| 5 | Connector registry, health checks, approval gate, publish connectors, the ten competitor modules | Criteria 20–21 | Per-platform credentials |
| 6 | Campaign versions, paid proposals, CRM, analytics ingestion, reports, budgets | Deliverable 3 (reports) built on connected data; budget gate tests | Platform access |
| 7 | UI to §19, responsive, deployment and test docs, full acceptance run | All 22 criteria, with output attached | None |

Each phase report lists: files created, files modified, features implemented, tests executed with output, test results, remaining dependencies, next step.

---

## 25. Risks and limits

1. **Telegram file size.** The cloud Bot API caps downloads at 20 MB. Larger files need a local Bot API server (D5).
2. **OCR and transcription quality.** Tesseract and Whisper are local and free, but accuracy varies with image and audio quality. Output carries an `confidence` value and the extraction method.
3. **Model output quality.** Free models vary. QC criteria catch structural failures, not every factual error. Verified facts are the only facts content may state.
4. **Competitor data.** Several sources are region-limited or require approval. Modules report `not_connected` rather than guessing.
5. **Platform policies.** Scraping and automated access are restricted by many platforms. The design uses official APIs and public pages only, and records limits.
6. **Duplicate stacks.** Until D1 is decided, both stacks keep running, and changes may need doing twice.
7. **SQLite under concurrent writes.** WAL mode and short transactions are required. Move to Postgres if write contention appears.
8. **Scope.** The 15-part brief is several months of engineering. Phases 1–7 are the realistic order; each phase is shippable on its own.

---

## 26. Credentials checklist (names only; never paste values into chat)

- `TELEGRAM_BOT_TOKEN`, `TELEGRAM_ALLOWED_CHAT_IDS`
- `GEMINI_API_KEY` or `GROQ_API_KEY` or `OPENROUTER_API_KEY` (any one, optional)
- Google service account JSON path (Search Console, GA4)
- `PAGESPEED_API_KEY`
- `META_APP_TOKEN` (Ad Library and Marketing API, per access rules)
- `GOOGLE_ADS_DEVELOPER_TOKEN` and OAuth client
- WordPress application password
- Per platform: LinkedIn, Facebook, Instagram, X, TikTok, YouTube app tokens
- Keyword or SEO provider key (for §12.1 and §13 modules 5, 6, 9)

---

## 27. Items still needed from you

1. Decision D1 (system of record) and D3 (remove the beacon and recorder)
2. The 138-task taxonomy file
3. Brand Bible files (one per brand)
4. Output of the baseline install and test run
5. Telegram bot token and test chat for Phase 2
