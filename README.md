# Self-Evolving Marketing OS

A free, self-hosted marketing system where **every campaign is a versioned organism**:

```
create version → measure → evaluate → diagnose → mutate → approve
              → test successor → promote, pause or kill → learn
```

If a version misses its target the system diagnoses why, generates an improved
successor with exactly one variable changed, waits for a human to approve it,
and then promotes, pauses or kills the losing version — keeping the history and
the lesson either way.

Nothing here costs money. Python, FastAPI, SQLAlchemy, SQLite, Pydantic v2,
APScheduler, a plain HTML/JS + Tailwind dashboard, the free Telegram Bot API,
Docker Compose, pytest, Ollama for local inference, and SQLite FTS5 (optionally
sentence-transformers + Chroma) for playbook retrieval.

---

## Quick start

### Docker (offline, mock provider)

```bash
docker compose up
# dashboard  http://localhost:8000
# API docs   http://localhost:8000/docs
```

That is the whole acceptance path: brands, campaigns, metrics and evolution
events all work with **no API key and no network**.

### Real local AI with Ollama

```bash
docker compose --profile ai up -d ollama
docker exec -it marketing-os-ollama ollama pull llama3.1:8b
LLM_PROVIDER=ollama docker compose up app
```

### Telegram (free Bot API)

```bash
export TELEGRAM_BOT_TOKEN=...        # from @BotFather
docker compose --profile bot up bot
```

### Without Docker

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt       # add --no-deps for a slim FTS5-only install
cp .env.example .env
python -m app.seed                    # create the schema and seed data
uvicorn app.main:app --reload         # http://localhost:8000
python -m app.telegram_bot            # optional, in a second shell
pytest                                # the test suite
```

---

## Providers

Only three are supported, and all three are free and self-hosted. Anything else
is rejected at startup.

| `LLM_PROVIDER`      | What it is                                            |
|---------------------|-------------------------------------------------------|
| `mock` *(default)*  | Deterministic stand-in. No model, no network, no cost. |
| `ollama`            | Local Ollama inference.                                |
| `openai_compatible` | A local OpenAI-shaped server (llama.cpp, LM Studio).   |

```env
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1:8b
```

---

## Database

Five SQLite tables, created by `app/db.py` and defined in `app/models.py`.

| Table               | Columns                                                                                                                                                                                                  |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `brands`            | id, name, industry, offer, audience, voice, constraints, emergency_stop                                                                                                                                   |
| `campaign_versions` | id, brand_id, parent_id, version, mutation_depth, name, channel, objective, audience, offer, creative, landing_page, daily_budget, target_cpa, target_roas, min_sample_spend, max_mutation_depth, status |
| `metric_snapshots`  | id, brand_id, campaign_id, snapshot_date, spend, revenue, leads, sales, impressions, clicks, source                                                                                                       |
| `evolution_events`  | id, brand_id, source_campaign_id, target_campaign_id, event_type, trigger_reason, diagnosis, root_cause, mutation_type, mutation_params, success_criteria, risks, kill_condition, status, approved        |
| `learning_memory`   | id, brand_id, campaign_id, pattern_hash, category, lesson_summary, evidence, strength                                                                                                                     |

**Campaign statuses:** `created`, `pending_approval`, `active`, `under_review`,
`paused`, `safe_mode`, `killed`.

A new campaign starts `created`. A successor starts `pending_approval`. A kill
archives and learns — campaign rows cannot be deleted at all; the ORM raises
`HistoryDeletionError` if anything tries.

---

## API

```
POST   /api/brands                          GET  /api/brands
GET    /api/brands/{id}                     PATCH /api/brands/{id}
POST   /api/brands/{id}/emergency-stop
GET    /api/brands/{id}/memory              GET  /api/brands/{id}/evolution-history

POST   /api/campaigns                       GET  /api/campaigns
GET    /api/campaigns/{id}                  PATCH /api/campaigns/{id}
POST   /api/campaigns/{id}/metrics          GET  /api/campaigns/{id}/metrics
GET    /api/campaigns/{id}/evaluation
POST   /api/campaigns/{id}/evolve
POST   /api/campaigns/{id}/approve
POST   /api/campaigns/{id}/pause
POST   /api/campaigns/{id}/kill

GET    /api/playbooks/search?q=...&k=3
GET    /api/health
```

Interactive docs at `/docs`.

---

## Evolution rules

1. Load brand, campaign and metrics.
2. Check the emergency stop.
3. Check minimum sample spend.
4. Calculate CPA, ROAS, CVR and CPL.
5. Compare with target CPA, target ROAS and the kill threshold.
6. Insufficient data → `insufficient_data`.
7. Target met → `maintain`.
8. Target missed → call the local LLM.
9. Validate the JSON with Pydantic.
10. Invalid → `safe_mode`; do not mutate.
11. Valid → create a child campaign version.
12. Apply the mutation to the child.
13. Create an evolution event.
14. Save learning memory.
15. Require approval.
16. Enforce max mutation depth.
17. Kill if the kill threshold or the depth limit is reached.

### AI JSON contract

The model must return exactly this object and nothing else:

```json
{
  "diagnosis": "string",
  "root_cause": "string",
  "mutation": {
    "type": "creative | audience | offer | landing_page | budget | channel",
    "params": {}
  },
  "success_criteria": {"cpa": 0, "roas": 0, "cvr": 0},
  "risks": "string",
  "kill_condition": "string"
}
```

It is validated with Pydantic (`extra="forbid"`, so a chatty model fails). On
failure the client retries twice; if it still fails the campaign is set to
`safe_mode`, the failure is logged, and **no successor is created and no money
is spent**.

---

## Guardrails

- Approval is required before activation.
- No evolution before minimum sample spend.
- One primary mutation per test.
- Maximum mutation depth 5.
- The emergency stop pauses live campaigns and blocks evolution.
- Every mutation, approval, kill and metric ingestion is logged to
  `evolution_events`.
- Kill preserves history and learning.

---

## Scheduler

Off by default (`SCHEDULER_ENABLED=false`). When enabled it runs six local jobs:

| Job                 | What it does                                                        |
|---------------------|---------------------------------------------------------------------|
| metric ingestion    | Imports CSVs dropped in `INBOX_DIR`, then moves them to `processed/` |
| evaluation          | Scores every live version against its target                        |
| evolution review    | Flags versions missing target (drafts successors if `AUTO_EVOLVE`)   |
| approval reminders  | Records a reminder per successor waiting at the gate                 |
| budget pacing       | Flags average daily spend above the approved budget                  |
| anomaly detection   | Flags spend spikes, spend collapses and conversion collapses         |

Even with `AUTO_EVOLVE=true` a scheduled successor still stops at the human
approval gate.

CSV format for the inbox:

```csv
campaign_id,snapshot_date,spend,revenue,leads,sales,impressions,clicks,source
1,2026-12-01,250.50,900,6,3,30000,600,platform
```

---

## Telegram commands

`/start` `/brands` `/status` `/evaluate <id>` `/evolve <id>` `/approve <id>`
`/pause <id>` `/kill <id> <reason>` `/stop` `/resume` `/memory` `/history` `/help`

The bot calls the HTTP API only — it never touches the database and never calls
a model, so every guardrail applies identically from a phone.

---





## AI Content Creator

Any tiny input — an idea, a product, a review, a competitor ad, a single word
— becomes a complete, reviewable package. Everything runs locally.

```
hint → infer intent → brand context → playbooks → 5 territories → score
     → select top 2–3 → master package → channel variants → visuals
     → QA → pending_review → owner approves → schedule → publish → measure → evolve
```

| Stage | Module | Deterministic? |
|---|---|---|
| Intent inference | `content_studio.py` | yes — goal, stage, channel and format from cues |
| Territories and scoring | `content_studio.py` | yes — 8 weighted criteria, repeatable |
| 31 content types | `generators.py` | structure yes, language from the model |
| Image prompts | `visuals.py` | yes — all 12 components, checked |
| Video scripts | `visuals.py` | yes — 5 scenes × 3 versions |
| 15 enhancements | `enhancements.py` | yes — scoring, compliance, contrast, learning |
| Pipeline and state | `content_service_studio.py` | approval enforced server-side |

**Toolchain, all free and self-hosted:** Ollama for text, ComfyUI or Stable
Diffusion for images, FFmpeg for assembly, Whisper for transcription, Piper
or Coqui for voiceover, BM25 over local markdown for retrieval, SQLite or
Postgres for storage. No paid API, no SaaS.

**Telegram:** `/content`, `/image`, `/video`, `/ad`, `/script`, `/email`,
`/seo`, `/landing`, `/ugc`, `/repurpose`, `/performance`, `/content-evolve`.

**The guarantee:** the bot generates and flags. Only the owner approves,
schedules or publishes — enforced in `content_models.transition`, not in the
UI. A flagged asset is never deleted; the flag rides with it until resolved.

## Hardening

| Concern | Where | Guarantee |
|---|---|---|
| Analytics imports | `imports.py` | CSV, adapters and webhook all keep the **raw payload, checksum and timestamp**; re-importing updates in place instead of double-counting |
| Controlled experiments | `experiments.py` | one primary variable per test; below the minimum sample the verdict is `insufficient_sample`, never a winner |
| Framework coverage | `frameworks.py`, `analytics.py` | SOSTAC, RACE, STP, JTBD, SWOT, PESTLE, AIDA/PAS/BAB, AARRR, KPI trees and attribution — all deterministic, all tested |
| Approval and publishing | `governance.py` | **the server refuses**, not the UI: unapproved work cannot publish, the bot cannot post, and every decision records who, what and when |
| Brand isolation | `core.py`, `security.py` | every brand-scoped table is bound by `brand_id`; tokens can be scoped per brand and a cross-brand read returns 403 |
| Evidence and claims | `governance.py` | sources attach to brand facts; a QA flag becomes a row that must be resolved, and the flagged draft is never deleted |
| Evolution safeguards | `evolve.py`, `evolution.py` | diagnosis recorded on every decision, mutation depth capped, approval required before a successor activates |
| Backup and portability | `backup.py` | backups are **verified by reading them back**; restore moves the live file aside first; per-brand JSON export |
| Operational monitoring | `ops.py` | failed jobs, retry streaks, scheduler staleness, provider DOWN states and import errors on one screen |

### Deployment

The default is `BIND_ADDRESS=127.0.0.1:8000` with no token — correct for a
laptop, wrong for anything reachable. `GET /api/security/posture` reports
exactly how exposed the deployment is and what to fix:

```bash
OWNER_TOKEN=$(python -c "import secrets; print(secrets.token_urlsafe(32))")
API_TOKENS="agency:another-token:1,2"   # scoped to brands 1 and 2 only
```

## Framework mapping

The rule: **frameworks inform decisions, deterministic code supplies facts,
the LLM interprets and drafts, the owner approves and publishes.**

| Framework | Module | Tables | API |
|---|---|---|---|
| SOSTAC | `frameworks.py`, `strategy_service.py` | brands, strategies, campaign_versions | `POST /brands/{id}/strategy/growth-plan` |
| RACE | `frameworks.py`, `analytics.py` | channels, campaign_versions, metric_snapshots | `GET /brands/{id}/funnel` |
| STP | `audience.py`, `core.py` | personas, segments | `POST /brands/{id}/personas/generate` |
| JTBD | `audience.py` | personas, customer_research | `POST /brands/{id}/research/customer` |
| SWOT | `strategy_service.py` | brands, competitors, market_research | `POST /brands/{id}/research/market` |
| PESTLE | `strategy_service.py` | market_research, risks | `POST /brands/{id}/research/market` |
| AIDA | `content_service.py` | assets, asset_versions | `POST /campaigns/{id}/assets/generate` |
| PAS | `content_service.py` | assets, asset_versions | `POST /campaigns/{id}/assets/generate` |
| BAB | `content_service.py` | assets, asset_versions | `POST /campaigns/{id}/assets/generate` |
| AARRR | `funnel_service.py`, `analytics.py` | funnel_events, metric_snapshots, experiments | `GET /brands/{id}/funnel` |
| Flywheel | `retention_service.py` | automations, customers, referrals | `POST /brands/{id}/automations` |
| KPI tree | `analytics.py` | kpis, metric_snapshots | `GET /brands/{id}/dashboard/executive` |
| Attribution | `analytics.py` | attributions, metric_snapshots | `POST /brands/{id}/attribution/run` |
| Experimentation | `experiments.py` | experiments, experiment_variants | `POST /brands/{id}/experiments` |
| Evolution | `evolution.py`, `evolve.py` | campaign_versions, evolution_events, learning_memory | `POST /campaigns/{id}/evolve` |

### Metric rules

Computed in `analytics.py`. The model is never asked to divide one number by
another, and division by zero returns `None` — "not measurable yet" — rather
than `0`, which would read as a real and excellent result.

```
CPA  = spend / sales        ROAS = revenue / spend
CVR  = sales / clicks       CPL  = spend / leads
```

### Execution flow

```
owner goal / scheduled job / webhook
  → coordinator.py      classify, pick roles, bind knowledge
  → frameworks.py       deterministic SOSTAC/RACE/STP/JTBD/SWOT/PESTLE/AIDA/PAS/BAB/AARRR
  → core.build_brand_context(brand_id)   frozen, WHERE brand_id = ?
  → roles.py            Planner → Builder → Engineer → Editor
  → llm.complete()      drafts only; never calculates
  → qa.py               deterministic scan, then AI pass
  → state machine       nothing reaches posted without the owner
  → analytics.py        CPA, ROAS, CVR, CPL, KPI tree, leaks
  → evolution.py        diagnose, mutate, approve, pause, kill
```

## The system map

Every job takes one path. There is no route that skips the isolation gate,
the QA gate or the owner.

```
ENTRY            owner goal · direct task · /team · scheduled · webhook
  ↓
KNOWLEDGE        12 frameworks · 7 pillars · 15 roles · BM25 → top 3 sections
  ↓
ISOLATION GATE   core.build_brand_context(brand_id) → frozen BrandContext
                 every query binds WHERE brand_id = ?
  ↓
COORDINATOR      simple or complex · 1 lead + ≤2 support · binds framework,
                 playbooks and the stage CTA rule. Generates nothing itself.
  ↓
PROJECT MEMORY   brand_id immutable · goal · steps · notes. Per project only.
  ↓
ROLE CHAIN       Planner → Builder → Engineer → Editor   (complex)
                 one specialist                           (simple)
  ↓
LLM              Groq → Gemini → OpenRouter → Ollama
                 429/5xx retry · 401/402/403 = DOWN · JSON repaired once
  ↓
QA GATE          deterministic scan, then AI pass
                 provider down → qa_status=unavailable, still queued
  ↓
STATE MACHINE    draft → qa_passed|qa_flagged|qa_unavailable → pending_review
                 → approved → posted → logged   (last two: owner only)
  ↓
METRICS          owner-entered or webhook · exact counts · leak diagnostics
  ↓
EVOLUTION        L0 frozen · L1 approval · L2 auto · ≥5 scored, ≥2 alive
  ↓
next job
```

### Invariants

| Invariant | Enforced by |
|---|---|
| One brand per call | `core.build_brand_context`, frozen dataclass, every query binds `brand_id` |
| Numbers come from code | `core.qa_scan` flags any figure absent from owner-written sources |
| One stage, one matching CTA | `core.STAGE_CTA`, written onto every work item |
| Nothing publishes without the owner | `WorkItem.transition` raises `OwnerOnlyTransition` |
| QA failure flags, never drops | `chain.apply_qa` returns `unavailable` and keeps the item queued |
| Evolution cannot touch L0 | `evolve.guard` raises `FrozenLayer` |

### Modules

| File | Does |
|---|---|
| `server.py` | entry layer: jobs, /team, webhook, state machine, analytics, evolution |
| `core.py` | isolation gate, funnel maths, stage→CTA, deterministic QA, thresholds |
| `coordinator.py` | classify, pick roles, bind framework and playbooks, open memory |
| `roles.py` | 19 role cards, the four-step chain, prompt assembly |
| `chain.py` | runs the chain, applies the QA gate, files the draft |
| `evolve.py` | blast radius, genes, breed/kill, playbook weighting |
| `llm.py` | free-tier failover with UP/THROTTLED/DOWN and per-provider quota |
| `playbooks.py` | BM25 over markdown, top 3 sections, framework lookup |
| `web.py` | research that summarises and cites, never stores an article |
| `db.py` | SQLite engine, session factory, declarative base |
| `telegram_bot.py` | thin client; `/team` files a job, and cannot approve |

## Playbooks

Markdown files in `knowledge/playbooks/` are chunked by heading and indexed
locally. Two backends, both free and offline:

| `VECTOR_BACKEND`  | How it searches                                                                     |
|-------------------|--------------------------------------------------------------------------------------|
| `fts5` *(default)*| SQLite full-text search. Ships with SQLite, no model download, instant start.         |
| `chroma`          | A local Chroma store with sentence-transformers embeddings, for semantic matching.    |

`sentence-transformers` and `chromadb` are in `requirements.txt` and the
Dockerfile installs the CPU-only torch wheel to keep the image reasonable. If
either import fails, or the embedding model has not been downloaded yet, search
falls back to FTS5 automatically — retrieval never hard-fails and never needs
the network. `GET /api/health` reports the backend actually in use, not the one
requested.

---

## Layout

```
backend/
├─ app/
│  ├─ config.py        settings; provider allow-list
│  ├─ db.py            SQLite engine, session factory, Base
│  ├─ models.py        the five tables and the status rules
│  ├─ schemas.py       Pydantic v2 models + the AI JSON contract
│  ├─ llm.py           mock / ollama / openai_compatible + validation
│  ├─ evaluation.py    metric maths and target verdicts
│  ├─ evolution.py     the 17-step loop, approve, pause, kill
│  ├─ playbooks.py     FTS5 retrieval, optional embeddings
│  ├─ api.py           FastAPI routes
│  ├─ scheduler.py     six APScheduler jobs
│  ├─ telegram_bot.py  free Bot API client
│  ├─ seed.py          schema init + example brand and campaign
│  └─ static/index.html  the dashboard
├─ knowledge/playbooks/  local Markdown
└─ tests/                pytest suite
```

## Tests

```bash
cd backend && pytest
```

The suite covers database creation and relationships, the status rules, metric
arithmetic, every evaluation verdict, the full evolution loop (including safe
mode, the depth ceiling and the emergency stop), the API, the scheduler jobs,
playbook retrieval and the Telegram command surface. It runs offline on the
mock provider with no keys.
