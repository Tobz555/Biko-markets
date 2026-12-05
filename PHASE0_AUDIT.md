# Phase 0: Audit of the existing project

Status: inspection complete. No feature code changed yet.
Scope: the zip `biko_markets_gitfull_file.zip` (root folder `agon-agent_2-bfdef05c`).

## 1. What was inspected

| Area | Files | Notes |
|---|---|---|
| Node API (Vercel serverless) | 55 files in `api/` | About 13,800 lines. Persistence through Supabase. |
| Python backend (Docker) | 76 files in `backend/app/`, 424 pytest test functions in `backend/tests/` | About 17,400 lines. Persistence through SQLite. |
| React frontend | `src/` (pages, components, lib, state) | Calls the Node API. Built with Vite, React 19, Tailwind. |
| Config and docs | `package.json`, tsconfigs, ESLint, `vercel.json`, `docker-compose.yml`, `MODEL_SETUP.md`, READMEs | |

## 2. Verification performed in this session

| Check | Result |
|---|---|
| `node --check` on all `api/*.js` | 55 of 55 pass |
| `python3 -m py_compile` on `backend/app` and `backend/tests` | 76 of 76 pass |
| `npm ci` (install from lockfile) | **Not run to completion.** The npm registry does not resolve from this sandbox. |
| `pip install` of backend requirements | **Not run.** PyPI does not resolve from this sandbox. |
| `pytest` (424 test functions) | **Not run.** Depends on the install above. |
| `tsc -b`, `vite build`, `eslint` | **Not run.** Depends on the npm install. |
| Live Telegram API call | **Not possible.** `api.telegram.org` is refused by the sandbox egress policy. |

No test has been reported as passing. Those checks must run on your machine or in CI before any change is called done.

## 3. Architecture: two parallel stacks

The project contains two complete systems that overlap. Each has its own database, Telegram bot, content generator and scheduler.

| Concern | Node / Vercel (`api/`) | Python / Docker (`backend/app/`) |
|---|---|---|
| Entry point | `api/*.js` serverless routes | `main.py`, `server.py`, `api.py` (FastAPI) |
| Database | Supabase (`api/db-client.js`) | SQLite via SQLAlchemy (`db.py`) |
| Telegram bot | `api/telegram-webhook.js` (624 lines), `api/telegram-ui.js` (803 lines) | `telegram_bot.py` (504 lines), polling |
| Content generation | `api/content.js`, `api/inference.js` | `content.py`, `content_service.py`, `generators.py` |
| Scheduling | `api/schedule.js`, `api/schedules.js` | `scheduler.py` (APScheduler) |
| Tests | None (no test script in `package.json`) | 424 pytest functions |
| Frontend served from | Vite build | Also a static `app/static/index.html` |

Duplicated concepts that need one owner: Telegram intake, database, content generation, scheduling, and the frontend (the Python static page and the React app).

**Recommendation (needs your decision):** make the Python backend the system of record. It has the test suite, a SQLite FTS5 retrieval layer, a worker-capable container, and a scheduler. Keep Vercel only for the static frontend, or retire it. Supabase would then become optional. Alternative: keep Supabase and make Node the owner. That needs a Supabase project and more work on the Python side.

## 4. The reported problems, traced in code

### 4.1 Telegram does not read documents (brief Part 5, step 2)

`api/telegram-webhook.js`, lines 517 to 525. For a photo, document or video, the handler:

1. Sets `kind` to `image`, `file` or `video`.
2. Stores only the file name (for example `telegram-file`) and the caption text.
3. Inserts an `inbox_items` row and replies.

It never calls Telegram's `getFile` method, never downloads the file, and never extracts text. **This is the root cause of "the bot does not read the content."** The Python bot has the same gap (`telegram_bot.py` has no file handling for documents).

### 4.2 Capabilities that are described but not implemented

These appear in UI copy or in JSON returned by `content_api.py` (lines 344 and 610), and in `visuals.py` (line 5). No import or call exists in the code.

| Claimed | Evidence in code |
|---|---|
| Whisper transcription | Only strings. No `whisper` import and no model call. |
| FFmpeg video assembly | Only strings. No `subprocess` call to ffmpeg. |
| Piper or Coqui voiceover | Only strings. |
| OCR on images | No OCR library in any requirements file. |
| PDF, DOCX, XLSX, PPTX extraction | No library in any requirements file. |

Per your brief, these must be built or clearly labelled as unavailable. They must not be presented as working.

### 4.3 "Today's Work" does not open the work (brief Part 4)

- There is no "Today's Work" navigation item in `src/`.
- `Calendar.tsx` line 256 has a "Today" button, but it only moves the calendar view to the current month.
- `DayPlan.tsx` renders a daily checklist. Ticks are saved through `api/day-plans.js`. Nothing executes a task, and the task has no detail page.

### 4.4 The 138-task taxonomy is not in this zip

A search of the whole repository for "138", "taxonomy" and "task_id" found no task library. The brief says to use the 138-task taxonomy as the baseline "where it exists." **Please send that file if it exists elsewhere.** Otherwise the taxonomy must be written from scratch against your 12 disciplines.

### 4.5 Keyless model provider

`MODEL_SETUP.md` says a keyless `pollinations` provider works out of the box. This is documented but not verified in this session, since the code could not be run. Verify it during Phase 1.

## 5. Working features (per code reading, not run)

These are present and look complete. They still need test runs.

- Multi-brand records, calendar slots, and approval gating for publishing (`publish.js`, `PublishTargets.tsx`).
- Publish adapters for Telegram, Discord, Slack, Mastodon and webhooks, with a receipt for each attempt (`publishers.js`).
- Model pool discovery and probing (`model-pool.js`, `model-registry.js`).
- Analytics ingestion and evolution logic in the Python backend.
- A 424-function pytest suite covering content, scheduling, telegram, database and evolution.

## 6. Security and privacy findings

1. **`index.html` contains a third-party page-view beacon.** On every top-level load, it posts a viewer ID and tournament ID to `designarena.ai`. It is marked as injected by the hosting tool.
2. **`index.html` contains a session recorder.** It records click positions, element text and classes, scroll depth, cursor paths, and keystrokes outside input fields, all stored in `sessionStorage` and sent to the parent window on request. It is loaded from `cdn.jsdelivr.net`.
3. **Both scripts should be removed for a client-facing tool, unless you intend them.** Changing this is a decision for you. I have not removed them.
4. Keys are read server-side (per `MODEL_SETUP.md`). Not verified in code yet.

## 7. Missing integrations (from brief Part 11)

Each connector is "not connected" until its credentials are set and a health check passes.

| Connector | State in code | Needed to connect |
|---|---|---|
| Telegram | Webhook and bot code exist. Documents not read. | `TELEGRAM_BOT_TOKEN`, allowed chat IDs |
| Google Search Console, GA4, PageSpeed | Not found | Google service account or OAuth |
| Google Ads, Meta Ads | Not found | Developer tokens, OAuth |
| WordPress, LinkedIn, Facebook, Instagram, X, TikTok, YouTube | Publish adapters for some; OAuth ones "need your app" | Per-platform app and token |
| Email, CRM | Not found | Provider credentials |
| AI models | Gemini, Groq, OpenRouter, Ollama, keyless | Keys per provider |

## 8. Gaps against the brief

| Brief part | Status |
|---|---|
| 3. Task library (138 tasks) | Not present in the zip |
| 4. Daily work desk and task state machine | Not present |
| 5. Telegram content intelligence | Not present. Documents are not read. |
| 6. Brand intelligence | Partly present (brands, brand kit, retrieval) |
| 7. SEO and GEO engine | Not found by name. To verify. |
| 8. Ten competitor tools | Not found. `scrape.js` may cover part of it. To verify. |
| 9. Five deliverables | Partly present (content, calendar, metrics) |
| 10. Specialist agents | Not found as agents. `agent.js` exists. To verify. |
| 12. Automation and governance | Partly present (scheduler, publish gate, kill switch). To verify. |
| 13. UI | React pages exist. Navigation differs from the brief. |

## 9. Proposed phases (same repository)

| Phase | Deliverable | Blocked on |
|---|---|---|
| 0 | This audit. Install and run the baseline (`npm ci`, `pytest`, `tsc`, `lint`, `build`). Record real results. | Network access or a local run |
| 1 | Pick the system of record. Remove the duplicated bot and database paths. Task library, daily work desk and state machine, persistence, real execution, audit log. | Decision in section 3 and the taxonomy file |
| 2 | Telegram intake: download with `getFile`, extract PDF, DOCX, PPTX, XLSX, text, URLs. OCR for images. Honest error when a format cannot be read. Brand prompt on successful read. | Bot token and a test chat |
| 3 | Brand intelligence and full content output: carousel copy, video scripts, long output as a `.docx`. | Brand Bible files |
| 4 | SEO and GEO: keyword clustering, page architecture, internal-link graph. No invented volumes. | A keyword data source |
| 5 | Competitor research tools with evidence fields. Connector registry with real health checks. Approval gate and publish receipts. | Per-platform credentials |
| 6 | Campaigns, paid media, CRM, analytics from real data, scheduler, kill switch, dry-run, budgets. | Platform access |
| 7 | UI to the brief's navigation. Deployment and test documentation. Full acceptance run. | None |

Each phase: files created and modified, tests run with real output, remaining dependencies, and the next step.

## 10. Decisions needed from you

1. Which backend is the system of record: Python (recommended) or Node/Supabase?
2. Remove the `designarena.ai` beacon and session recorder from `index.html`? (Recommended: yes.)
3. Send the 138-task taxonomy file if it exists.
4. Run the baseline (`npm ci`, `pip install -r backend/requirements.txt`, `pytest`) on a machine with network access, and send the output. This sandbox cannot run them.
5. Which Telegram bot token and chat should be used for live testing of Phase 2?
