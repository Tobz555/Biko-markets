# Biko OS — Complete Integrated Source File

This is the single-file, readable source edition of the integrated Biko OS project. Each section is the full content of one project file; the heading records its intended path. To run the project, recreate these paths as individual files. This document is not itself an executable replacement for the project folder.

Included project files: 42

## Important implementation notes

- The existing Express/TypeScript/SQLite architecture was preserved rather than replaced with a different stack.
- The five requested deliverables are implemented as skills and registered in the existing executor.
- Competitor extraction uses public pages and the Wayback availability API; Meta/Google page extraction is best-effort and may be blocked or changed by providers.
- No fake competitor data is returned when extraction fails.
- The exact 138 individual task definitions were not present in the supplied blueprint. The taxonomy validator is ready to validate the complete catalogue once provided.
- This source has not been dependency-installed or runtime-tested in this environment. Install dependencies, install Chromium, then run typecheck/tests before deployment.

---

## File: `biko-autonomous-marketing-agent/AI-AGENTS.md`

````markdown
# Biko OS — AI Coding Agent Instructions

You are a senior TypeScript engineer working in an existing production-oriented codebase. Extend the current architecture; do not silently replace it.

## Non-negotiable rules
1. Do not use `any`; validate external inputs and provider responses with Zod or narrow runtime guards.
2. Every tool invocation must be audited through the execution context.
3. Make tools idempotent where possible; document unavoidable non-idempotent behaviour.
4. Mutations must implement a dry-run path and remain disabled by default.
5. Use the executor's `{{variable}}` template resolution for skill-step data flow.
6. Fail closed: missing credentials, blocked pages and malformed responses are errors, not fabricated outputs.
7. Do not bypass authentication, paywalls, CAPTCHAs, rate limits or access controls.
8. Never invent analytics, competitor ads, audience demographics or performance metrics. Mark inference as inference.
9. Rollback only when a real compensating action exists; do not claim rollback support otherwise.
10. Add tests for schemas, template resolution, risk gates, idempotency and provider failures.

## Change discipline
- Preserve existing IDs and API contracts unless a migration is included.
- Update `.env.example`, README and build notes when adding integrations.
- Never commit `.env`, tokens, client secrets or database files.
- State what was and was not tested; do not claim runtime verification without running it.
````

---

## File: `biko-autonomous-marketing-agent/ARCHITECTURE.md`

````markdown
# Biko OS — Architecture

## Current implementation baseline
- **Backend:** Node.js 20+, TypeScript, Express gateway.
- **Frontend:** existing browser workspace (HTML/CSS/JS) served by the gateway.
- **Database:** SQLite via better-sqlite3.
- **Automation:** scheduler plus skill executor.
- **Bot:** grammY Telegram integration.
- **Validation:** Zod schemas.
- **AI:** Gemini API integration in the existing `llm.generate` tool.
- **External data:** Google Search Console, PageSpeed Insights, GitHub, Brave Search (studio), and public competitor sources.

React 19, Vite, Hono, Drizzle, Turso and Playwright are possible future migrations, not claims about the current running stack. The current project remains on its existing Express/SQLite architecture to avoid an unnecessary rewrite.

## Execution flow
```text
Scheduler / Web / Telegram
          |
          v
     Skill Executor <---- validated task taxonomy
          |
          v
   Zod input validation
          |
          v
  Risk / approval / dry-run gate
          |
          v
     Tool Registry
      |    |     |
      |    |     +--> Public competitor sources
      |    +--------> GSC / PSI / GitHub / LLM
      +-------------> SQLite audit + reports
          |
          v
    Telegram notification
```

## Data flow and boundaries
- Each skill declares ordered steps, tool IDs, output keys and input schema.
- Templates resolve only from validated inputs, dates and prior step outputs.
- Tool registry is the only route to external actions.
- Audit rows record success/failure, dry-run state and diffs.
- Public web extraction is best-effort and must respect source terms, robots/access controls and rate limits.
- Secrets are environment variables; never store API keys in source, reports or logs.
````

---

## File: `biko-autonomous-marketing-agent/BUILD_NOTES.md`

````markdown
# Build notes — AI Studio extension

Added a browser-based studio, persistent brand profiles, feedback memory, live Brave web search, OpenAI-compatible text/image/speech integrations, and configurable Replicate video prediction submission. The web app is served by the same Express process as the autonomous worker.

Verification must be performed on a host with Node.js 20+, npm registry access, and configured API keys. Do not claim media generation or live search is connected until `/api/health` shows the corresponding provider configured and a real request succeeds.
````

---

## File: `biko-autonomous-marketing-agent/DESIGN-SYSTEM.md`

````markdown
# Biko OS — Design System

## Visual direction
Dark, high-contrast, data-dense marketing command centre: a “Bloomberg Terminal for Marketing” feel without sacrificing readability.

## Tokens
```css
:root {
  --bg-base: #0A0A0A;
  --bg-surface: #171717;
  --text-primary: #EDEDED;
  --text-secondary: #A3A3A3;
  --accent: #3B82F6;
  --success: #10B981;
  --warning: #F59E0B;
  --danger: #EF4444;
}
```

## Typography
- Interface/data: Geist Mono or JetBrains Mono.
- Headings and body: Inter.

## Components
- Dense data tables with sticky headers, clear empty/error states and aligned numeric values.
- Approval cards showing action, target, risk tier, diff, requester and expiry; Approve/Reject must be distinct.
- Diff viewers with additions/removals and a plain-language impact summary.
- Status labels for queued, running, succeeded, failed, awaiting approval and blocked.
- Every chart/report must expose date range, source and last-updated time.
- Responsive web workspace; keyboard focus and accessible contrast are required.
````

---

## File: `biko-autonomous-marketing-agent/PRODUCT-REQUIREMENTS.md`

````markdown
# Biko OS — Product Requirements Document

## Purpose
Biko OS is an AI-driven digital marketing operating system that plans, drafts, analyses, coordinates and (where explicitly authorised) executes marketing work across 12 disciplines. The product is designed to support a 138-task taxonomy. The complete 138 task definitions must be supplied as a versioned data file before the system may claim full taxonomy coverage; the current source material defines the system shape and broad responsibility areas, not all 138 atomic tasks.

## Core workflow
1. **Ingest:** connect approved client data sources such as Google Search Console, PageSpeed Insights, analytics/ad platforms and public competitor-intelligence sources.
2. **Decide:** specialist agents turn validated inputs and task definitions into recommendations.
3. **Approve:** read-only T0 and safe T1 work can run under configured policy; higher-risk T2/T3/T4 actions require explicit approval or remain blocked.
4. **Execute:** the runtime calls registered tools with schema validation, idempotency controls, audit logging and dry-run support for mutations.
5. **Report:** generate client-facing briefs, copy, performance reports, content calendars and audience research.

## Core product capabilities
- Versioned task taxonomy with Zod validation and task-to-skill mapping.
- Dual surface: web workspace for strategy/content/reporting and Telegram for alerts/approvals.
- Brand/client workspaces with saved brand voice, audience, products, restrictions and feedback.
- Competitor intelligence using public sources; no login bypass, CAPTCHA bypass or access-control circumvention.
- Five deliverable skills: campaign brief, ad/email copy, campaign reporting, content calendar and audience research.
- Guardrails: global kill switch, dry-run default, spend/budget limits, approval gates, audit trail and rollback where a tool supports it.

## Acceptance criteria
- All inputs and outputs are validated; failed extraction is reported as unavailable, never replaced with fabricated sample data.
- Every tool call is audited.
- Repeated runs are idempotent or explicitly marked as repeatable.
- Mutations default to dry-run and cannot bypass approval policy.
- Reports identify source periods and distinguish measured facts from AI interpretation.
- Missing credentials or inaccessible sources produce actionable integration errors.
````

---

## File: `biko-autonomous-marketing-agent/README.md`

````markdown
# Biko Autonomous Marketing Agent + AI Marketing Studio

This is a runnable TypeScript/Node.js backend and browser-based creative workspace, not a static mock-up. It combines the original autonomous SEO agent with a built-in AI content studio.

## Included
- Original four autonomous skills: weekly SEO analytics, technical crawl audit, broken-link recommendations/approved GitHub PRs, and blog drafting.
- Browser workspace for captions, write-ons, scripts, blogs, strategy, content plans, image generation, voice/audio generation and video-generation jobs.
- Editable content editor and saved content library.
- Brand profiles: brand voice, audience, products/services, pillars and restrictions.
- Persistent learning memory: user feedback is stored against a brand and supplied to future AI generations. This is retrieval-based adaptation, not model-weight training.
- Live web research through Brave Search, with results passed into the AI for a source-grounded research brief.
- SQLite persistence for brands, content, feedback, learned preferences and research cache.
- Original approval guardrails, scheduler, audit trail and Telegram controls.

## Requirements
Node.js 20+ and npm. Create `.env` from `.env.example` and configure credentials. `OPENAI_API_KEY` enables AI text, images and speech. `BRAVE_SEARCH_API_KEY` enables live web search. `REPLICATE_API_TOKEN` plus `REPLICATE_VIDEO_MODEL` enables video-generation jobs; the configured model must accept `prompt`, `duration`, and `aspect_ratio` inputs. Provider availability, model access and quotas depend on your accounts.

## Run
```bash
cd gateway
npm install
cp .env.example .env
# Edit .env and add API keys
npm run typecheck
npm run build
npm start
```
Open http://localhost:8787. The service exposes `/api/health` so the UI reports which integrations are configured. The studio starts alongside the autonomous scheduler.

## Important operational notes
- This app cannot be “fully connected to the Internet” without network access on the host and valid search/provider credentials. It uses a live Brave Search API connection; it does not crawl or ingest the entire Internet.
- “Learns” means persistent brand-specific memory and feedback retrieval. It does not fine-tune or retrain the underlying model.
- Text generation, image generation and speech generation use OpenAI APIs. Audio is saved locally. Video generation is submitted to a configurable Replicate model; model-specific inputs may need adjustment and a prediction may finish asynchronously.
- Image API responses can be returned as a URL or base64. The UI currently links URL outputs; use a compatible account/model response that returns URLs, or extend the storage handler for base64.
- Upload endpoint stores files for future creative workflows; it does not yet parse every file format or provide transcription/transcoding for arbitrary uploaded media.
- Never expose `.env`, API keys or the admin port publicly without HTTPS, authentication and a reverse proxy. This release is a single-workspace local/server deployment, not a hardened multi-tenant SaaS.
- Keep autonomous actions in dry-run mode until reviewed. No credentials are included.

## Biko OS blueprint integration
The project now includes `PRODUCT-REQUIREMENTS.md`, `DESIGN-SYSTEM.md`, `ARCHITECTURE.md`, and `AI-AGENTS.md`; public competitor research tools for Meta Ad Library, Google Ads Transparency and Wayback; and five new skills for campaign briefs, ad/email copy, campaign reporting, 30-day calendars and audience research.

The competitor page extractors are best-effort and can fail when a provider changes its page or blocks automated access. They never return fabricated sample ads. The Wayback tool uses the public availability API. Playwright browser installation may require `npx playwright install chromium` on the deployment host.

The taxonomy validator requires a separate versioned catalogue containing exactly 138 unique task records. The supplied blueprint describes that target count but does not include all 138 task definitions; do not claim full task coverage until that catalogue is populated.

## Biko OS blueprint integration
The project now includes `PRODUCT-REQUIREMENTS.md`, `DESIGN-SYSTEM.md`, `ARCHITECTURE.md`, and `AI-AGENTS.md`; public competitor research tools for Meta Ad Library, Google Ads Transparency and Wayback; and five new skills for campaign briefs, ad/email copy, campaign reporting, 30-day calendars and audience research.

The competitor page extractors are best-effort and can fail when a provider changes its page or blocks automated access. They never return fabricated sample ads. The Wayback tool uses the public availability API. Playwright browser installation may require `npx playwright install chromium` on the deployment host.

The taxonomy validator requires a separate versioned catalogue containing exactly 138 unique task records. The supplied blueprint describes that target count but does not include all 138 task definitions; do not claim full task coverage until that catalogue is populated.
````

---

## File: `biko-autonomous-marketing-agent/docker-compose.yml`

````yaml
services:
  biko-agent:
    build: ./gateway
    restart: unless-stopped
    ports:
      - "8787:8787"
    env_file:
      - ./gateway/.env
    volumes:
      - biko-data:/app/data
      - biko-reports:/app/reports
      - biko-uploads:/app/uploads
volumes:
  biko-data:
  biko-reports:
  biko-uploads:
````

---

## File: `biko-autonomous-marketing-agent/gateway/.env.example`

````text
# AI text, image and speech generation
OPENAI_API_KEY=
OPENAI_MODEL=gpt-4.1-mini
OPENAI_IMAGE_MODEL=gpt-image-1
OPENAI_TTS_MODEL=gpt-4o-mini-tts
OPENAI_BASE_URL=https://api.openai.com/v1/chat/completions
# Live Internet search / research
BRAVE_SEARCH_API_KEY=
# Video generation through Replicate; choose a model that supports prompt, duration, aspect_ratio
REPLICATE_API_TOKEN=
REPLICATE_VIDEO_MODEL=
# Original SEO agent integrations
CLIENT_SITE_URL=
CLIENT_TELEGRAM_CHAT_ID=
GEMINI_API_KEY=
GSC_CLIENT_ID=
GSC_CLIENT_SECRET=
GSC_REFRESH_TOKEN=
PSI_API_KEY=
GITHUB_TOKEN=
GITHUB_OWNER=
GITHUB_REPO=
GITHUB_BASE_BRANCH=main
GITHUB_REDIRECTS_PATH=public/_redirects
BOT_TOKEN=
APPROVER_CHAT_ID=
GLOBAL_DRY_RUN=true
# Runtime
PORT=8787
DB_PATH=./biko.db
DATA_DIR=./data
UPLOAD_DIR=./uploads
REPORTS_DIR=./reports
````

---

## File: `biko-autonomous-marketing-agent/gateway/.gitignore`

````text
node_modules/
dist/
.env
*.db
*.db-shm
*.db-wal
reports/
````

---

## File: `biko-autonomous-marketing-agent/gateway/BUILD_NOTES.md`

````markdown
# Build notes — AI Studio extension

Added a browser-based studio, persistent brand profiles, feedback memory, live Brave web search, OpenAI-compatible text/image/speech integrations, and configurable Replicate video prediction submission. The web app is served by the same Express process as the autonomous worker.

Verification must be performed on a host with Node.js 20+, npm registry access, and configured API keys. Do not claim media generation or live search is connected until `/api/health` shows the corresponding provider configured and a real request succeeds.
````

---

## File: `biko-autonomous-marketing-agent/gateway/Dockerfile`

````text
FROM node:22-bookworm-slim AS build
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends python3 make g++ && rm -rf /var/lib/apt/lists/*
COPY package*.json ./
RUN npm install
COPY tsconfig.json ./
COPY src ./src
RUN npm run build

FROM node:22-bookworm-slim AS runtime
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends python3 make g++ && rm -rf /var/lib/apt/lists/*
COPY package*.json ./
RUN npm install --omit=dev
COPY --from=build /app/dist ./dist
RUN mkdir -p /app/data /app/reports
ENV DB_PATH=/app/data/biko.db
CMD ["npm", "run", "start:prod"]
````

---

## File: `biko-autonomous-marketing-agent/gateway/README.md`

````markdown
# Biko Autonomous Marketing Agent + AI Marketing Studio

This is a runnable TypeScript/Node.js backend and browser-based creative workspace, not a static mock-up. It combines the original autonomous SEO agent with a built-in AI content studio.

## Included
- Original four autonomous skills: weekly SEO analytics, technical crawl audit, broken-link recommendations/approved GitHub PRs, and blog drafting.
- Browser workspace for captions, write-ons, scripts, blogs, strategy, content plans, image generation, voice/audio generation and video-generation jobs.
- Editable content editor and saved content library.
- Brand profiles: brand voice, audience, products/services, pillars and restrictions.
- Persistent learning memory: user feedback is stored against a brand and supplied to future AI generations. This is retrieval-based adaptation, not model-weight training.
- Live web research through Brave Search, with results passed into the AI for a source-grounded research brief.
- SQLite persistence for brands, content, feedback, learned preferences and research cache.
- Original approval guardrails, scheduler, audit trail and Telegram controls.

## Requirements
Node.js 20+ and npm. Create `.env` from `.env.example` and configure credentials. `OPENAI_API_KEY` enables AI text, images and speech. `BRAVE_SEARCH_API_KEY` enables live web search. `REPLICATE_API_TOKEN` plus `REPLICATE_VIDEO_MODEL` enables video-generation jobs; the configured model must accept `prompt`, `duration`, and `aspect_ratio` inputs. Provider availability, model access and quotas depend on your accounts.

## Run
```bash
cd gateway
npm install
cp .env.example .env
# Edit .env and add API keys
npm run typecheck
npm run build
npm start
```
Open http://localhost:8787. The service exposes `/api/health` so the UI reports which integrations are configured. The studio starts alongside the autonomous scheduler.

## Important operational notes
- This app cannot be “fully connected to the Internet” without network access on the host and valid search/provider credentials. It uses a live Brave Search API connection; it does not crawl or ingest the entire Internet.
- “Learns” means persistent brand-specific memory and feedback retrieval. It does not fine-tune or retrain the underlying model.
- Text generation, image generation and speech generation use OpenAI APIs. Audio is saved locally. Video generation is submitted to a configurable Replicate model; model-specific inputs may need adjustment and a prediction may finish asynchronously.
- Image API responses can be returned as a URL or base64. The UI currently links URL outputs; use a compatible account/model response that returns URLs, or extend the storage handler for base64.
- Upload endpoint stores files for future creative workflows; it does not yet parse every file format or provide transcription/transcoding for arbitrary uploaded media.
- Never expose `.env`, API keys or the admin port publicly without HTTPS, authentication and a reverse proxy. This release is a single-workspace local/server deployment, not a hardened multi-tenant SaaS.
- Keep autonomous actions in dry-run mode until reviewed. No credentials are included.
````

---

## File: `biko-autonomous-marketing-agent/gateway/package.json`

````json
{
  "name": "biko-autonomous-marketing-agent",
  "private": true,
  "version": "2.0.0",
  "type": "module",
  "scripts": {
    "dev": "tsx watch src/index.ts",
    "start": "tsx src/index.ts",
    "tick": "tsx src/index.ts --once",
    "typecheck": "tsc --noEmit",
    "test": "tsx --test src/**/*.test.ts",
    "build": "tsc",
    "start:prod": "node dist/index.js"
  },
  "dependencies": {
    "googleapis": "144.0.0",
    "grammy": "1.33.0",
    "better-sqlite3": "11.7.0",
    "zod": "3.23.8",
    "node-cron": "3.0.3",
    "dotenv": "16.4.7",
    "tsx": "4.19.2",
    "express": "^4.21.2",
    "cors": "^2.8.5",
    "multer": "^1.4.5-lts.1",
    "playwright": "^1.49.1"
  },
  "devDependencies": {
    "typescript": "5.7.2",
    "@types/node": "22.10.2",
    "@types/better-sqlite3": "7.6.12",
    "@types/express": "^5.0.0",
    "@types/cors": "^2.8.17",
    "@types/multer": "^1.4.12"
  }
}
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/index.ts`

````text
import 'dotenv/config';
import Database from 'better-sqlite3';
import { runSkill, approveRecommendation, type Skill } from './runtime/executor.js';
import { startScheduler } from './runtime/scheduler.js';
import { Bot } from 'grammy';
import './tools/gsc.js';
import './tools/psi.js';
import './tools/crawler.js';
import './tools/llm.js';
import './tools/audit.js';
import { startStudioServer } from './studio/server.js';
import './tools/github.js';
import './tools/competitor.js';
import './tools/competitor.js';
import { weeklyReportSkill } from './skills/analytics.weekly_report.js';
import { crawlAuditSkill } from './skills/seo.crawl_audit.js';
import { fixBrokenLinksSkill } from './skills/seo.fix_broken_links.js';
import { blogDraftSkill } from './skills/content.blog_draft.js';
import { campaignBriefSkill } from './skills/strategy.campaign_brief.js';
import { adCopySkill } from './skills/content.ad_copy.js';
import { campaignReportingSkill } from './skills/analytics.campaign_reporting.js';
import { contentCalendarSkill } from './skills/strategy.content_calendar.js';
import { audienceResearchSkill } from './skills/strategy.audience_research.js';
import { campaignBriefSkill } from './skills/strategy.campaign_brief.js';
import { adCopySkill } from './skills/content.ad_copy.js';
import { campaignReportingSkill } from './skills/analytics.campaign_reporting.js';
import { contentCalendarSkill } from './skills/strategy.content_calendar.js';
import { audienceResearchSkill } from './skills/strategy.audience_research.js';

const SKILLS = new Map<string, Skill>(
  [weeklyReportSkill, crawlAuditSkill, fixBrokenLinksSkill, blogDraftSkill, campaignBriefSkill, adCopySkill, campaignReportingSkill, contentCalendarSkill, audienceResearchSkill].map((s): [string, Skill] => [s.id, s]),
);

const db = new Database(process.env.DB_PATH ?? './biko.db');
db.exec(`
  CREATE TABLE IF NOT EXISTS clients (
    id TEXT PRIMARY KEY, site_url TEXT, telegram_chat_id TEXT, skills TEXT,
    next_run_at TEXT, status TEXT DEFAULT 'active', guardrails TEXT
  );
  CREATE TABLE IF NOT EXISTS executions (
    id TEXT PRIMARY KEY, skill_id TEXT, client_id TEXT, inputs TEXT,
    outputs TEXT, status TEXT, dry_run INTEGER, recommendation_id TEXT,
    started_at TEXT, finished_at TEXT
  );
  CREATE TABLE IF NOT EXISTS tool_calls (
    id TEXT PRIMARY KEY, execution_id TEXT, tool_id TEXT, args TEXT,
    dry_run INTEGER, ok INTEGER, diff TEXT, error TEXT, created_at TEXT
  );
  CREATE TABLE IF NOT EXISTS client_skill_schedules (
    client_id TEXT NOT NULL, skill_id TEXT NOT NULL, interval_minutes INTEGER NOT NULL,
    next_run_at TEXT NOT NULL DEFAULT (datetime('now')), enabled INTEGER NOT NULL DEFAULT 1,
    PRIMARY KEY (client_id, skill_id)
  );
  CREATE TABLE IF NOT EXISTS recommendations (
    id TEXT PRIMARY KEY, skill_id TEXT, client_id TEXT, args TEXT,
    status TEXT, created_at TEXT, decided_at TEXT
  );
`);

// Seed a client from env on first boot.
if (process.env.CLIENT_SITE_URL) {
  db.prepare(
    `INSERT OR IGNORE INTO clients (id, site_url, telegram_chat_id, skills, guardrails)
     VALUES (?, ?, ?, ?, ?)`,
  ).run(
    'pilot',
    process.env.CLIENT_SITE_URL,
    process.env.CLIENT_TELEGRAM_CHAT_ID ?? '',
    JSON.stringify([...SKILLS.keys()]),
    JSON.stringify({ globalDryRun: process.env.GLOBAL_DRY_RUN !== 'false', dailySpendCapUsd: 100, maxBudgetChangePct: 0.2, alwaysApproveToolIds: [], killSwitch: false }),
  );
}

// Independent cadences: analytics weekly, crawl daily, redirects weekly, blog monthly.
const cadence = new Map<string, number>([[weeklyReportSkill.id, 10080], [crawlAuditSkill.id, 1440], [fixBrokenLinksSkill.id, 10080], [blogDraftSkill.id, 43200], [campaignReportingSkill.id, 10080], [contentCalendarSkill.id, 43200]]);
const activeClients = db.prepare(`SELECT id FROM clients WHERE status='active'`).all() as Array<{id:string}>;
for (const client of activeClients) for (const [skillId, minutes] of cadence) {
  db.prepare(`INSERT OR IGNORE INTO client_skill_schedules (client_id,skill_id,interval_minutes,next_run_at,enabled) VALUES (?,?,?,datetime('now'),1)`).run(client.id,skillId,minutes);
}

// CLI safety/configuration commands.
const setDryRunIndex = process.argv.indexOf('--set-dry-run');
if (setDryRunIndex >= 0) {
  const value = process.argv[setDryRunIndex + 1];
  if (!['true','false'].includes(value)) throw new Error('Use --set-dry-run true|false');
  const rows = db.prepare(`SELECT id,guardrails FROM clients`).all() as Array<{id:string;guardrails:string|null}>;
  for (const row of rows) { const g = {dailySpendCapUsd:100,maxBudgetChangePct:0.2,alwaysApproveToolIds:[],globalDryRun:true,killSwitch:false,...(row.guardrails?JSON.parse(row.guardrails):{}),globalDryRun:value==='true'}; db.prepare(`UPDATE clients SET guardrails=? WHERE id=?`).run(JSON.stringify(g),row.id); }
  console.log(`Global dry-run set to ${value} for ${rows.length} client(s).`);
  process.exit(0);
}

// CLI: --once runs every skill for every active client and exits.
if (process.argv.includes('--once')) {
  const clients = db.prepare(`SELECT * FROM clients WHERE status='active'`).all() as any[];
  for (const c of clients) {
    for (const s of SKILLS.values()) {
      const r = await runSkill(db, s, { siteUrl: c.site_url, telegramChatId: c.telegram_chat_id }, { clientId: c.id });
      console.log(`${s.id} → ${r.status} (dryRun=${r.dryRun})`);
    }
  }
  process.exit(0);
}

startScheduler(db, SKILLS);
startStudioServer(db);

// Telegram bot: /approve <recId>, /reject <recId>, /status <execId>
const token = process.env.BOT_TOKEN;
if (token) {
  const bot = new Bot(token);
  bot.command('approve', async (ctx) => {
    const id = ctx.match?.trim();
    if (!id) return ctx.reply('Usage: /approve <recommendationId>');
    if (!process.env.APPROVER_CHAT_ID) return ctx.reply('Approvals are disabled until APPROVER_CHAT_ID is set in .env.');
    if (String(ctx.chat.id) !== process.env.APPROVER_CHAT_ID) return ctx.reply('You are not authorized to approve actions.');
    const result = await approveRecommendation(db,id);
    if (result.status === 'approved') return ctx.reply(`Approved and executed. ${String(JSON.stringify(result.result)).slice(0,2500)}`);
    if (result.status === 'dry_run') return ctx.reply(`Still in dry-run mode; no change made. ${String(JSON.stringify(result.result)).slice(0,2500)} Set GLOBAL_DRY_RUN=false / run --set-dry-run false, then approve again.`);
    return ctx.reply(`${result.status}: ${result.reason ?? 'Unable to approve this action.'}`);
  });
  bot.command('show', async (ctx) => {
    const id = ctx.match?.trim();
    if (!id) return ctx.reply('Usage: /show <recommendationId>');
    const row = db.prepare(`SELECT args,status FROM recommendations WHERE id=?`).get(id) as {args:string;status:string}|undefined;
    if (!row) return ctx.reply('Recommendation not found.');
    const payload = JSON.parse(row.args);
    let proposal: unknown = payload.args;
    if (payload.toolId === 'github.commit_redirects' && typeof payload.args?.redirects === 'string') { try { proposal = JSON.parse(payload.args.redirects); } catch { proposal = payload.args.redirects; } }
    return ctx.reply(`Status: ${row.status}\nTool: ${payload.toolId}\nProposed redirects:\n${String(JSON.stringify(proposal,null,2)).slice(0,3300)}`);
  });
  bot.command('pending', async (ctx) => {
    const rows = db.prepare(`SELECT id,skill_id,created_at FROM recommendations WHERE status='proposed' ORDER BY created_at DESC LIMIT 10`).all() as Array<{id:string;skill_id:string;created_at:string}>;
    return ctx.reply(rows.map(r=>`${r.id} — ${r.skill_id} (${r.created_at})`).join('\n') || 'No pending approvals.');
  });
  bot.command('reject', async (ctx) => {
    if (!process.env.APPROVER_CHAT_ID || String(ctx.chat.id) !== process.env.APPROVER_CHAT_ID) return ctx.reply('You are not authorized to reject actions.');
    const id = ctx.match?.trim();
    if (!id) return ctx.reply('Usage: /reject <recommendationId>');
    const changed = db.prepare(`UPDATE recommendations SET status='rejected', decided_at=datetime('now') WHERE id=? AND status='proposed'`).run(id);
    if (!changed.changes) return ctx.reply('Unknown or already-decided recommendation.');
    return ctx.reply('Rejected.');
  });
  bot.command('status', async (ctx) => {
    const rows = db.prepare(`SELECT skill_id, status, dry_run, started_at FROM executions ORDER BY started_at DESC LIMIT 10`).all() as any[];
    return ctx.reply(rows.map((r) => `${r.skill_id}: ${r.status}${r.dry_run ? ' [dry]' : ''}`).join('\n') || 'No executions yet.');
  });
  bot.start();
  console.log('[bot] started');
}
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/runtime/executor.test.ts`

````text
import test from 'node:test';
import assert from 'node:assert/strict';
import { resolveTemplates } from './executor.js';

test('template resolver preserves typed values for whole-token references', () => {
  const result = resolveTemplates({ maxUrls: '{{inputs.maxUrls}}' }, { inputs: { maxUrls: 25 }, outputs: {} });
  assert.equal(result.maxUrls, 25);
});

test('template resolver interpolates objects as JSON inside prompts', () => {
  const result = resolveTemplates({ prompt: 'Data: {{search.rows}}' }, { inputs: {}, outputs: { search: { rows: [{ clicks: 7 }] } } });
  assert.equal(result.prompt, 'Data: [{"clicks":7}]');
});

test('template resolver provides date variables', () => {
  const result = resolveTemplates({ start: '{{dates.daysAgo}}', end: '{{dates.today}}' }, { inputs: { days: 14 }, outputs: {} });
  assert.match(String(result.start), /^\d{4}-\d{2}-\d{2}$/);
  assert.match(String(result.end), /^\d{4}-\d{2}-\d{2}$/);
});
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/runtime/executor.ts`

````text
import { randomUUID } from 'node:crypto';
import { z } from 'zod';
import type Database from 'better-sqlite3';
import { getTool, type ToolCtx } from './registry.js';
import { canMutate, loadGuardrails } from './guardrails.js';

export interface SkillStep { toolId: string; outputKey?: string; args: Record<string, unknown>; continueOnError?: boolean; rollbackToolId?: string; rollbackArgs?: Record<string, unknown> }
export interface Skill { id: string; agent: string; title: string; inputSchema: z.ZodType<unknown>; preconditions?: string[]; steps: SkillStep[]; emitsRecommendation: boolean }
export interface ExecutionResult { id: string; skillId: string; status: 'succeeded'|'failed'|'rolled_back'|'awaiting_approval'|'aborted'; dryRun: boolean; outputs: Record<string, unknown>; calls: Array<{toolId:string;ok:boolean;dryRun:boolean;error?:string;diff?:unknown}>; recommendationId?: string }

export async function runSkill(db: Database.Database, skill: Skill, rawInputs: unknown, opts: {clientId:string; telegramUserId?:number; approved?:boolean; force?:boolean}): Promise<ExecutionResult> {
  const inputs = skill.inputSchema.parse(rawInputs) as Record<string, unknown>;
  const guard = loadGuardrails(db, opts.clientId);
  const execId = randomUUID();
  if (!opts.force) {
    const dup = db.prepare(`SELECT id FROM executions WHERE skill_id=? AND client_id=? AND inputs=? AND status='succeeded' AND date(started_at)=date('now')`).get(skill.id, opts.clientId, JSON.stringify(inputs));
    if (dup) return {id:execId,skillId:skill.id,status:'succeeded',dryRun:guard.globalDryRun,outputs:{skipped:'Already completed today; use --force to rerun'},calls:[]};
  }
  db.prepare(`INSERT INTO executions (id,skill_id,client_id,inputs,status,dry_run,started_at) VALUES (?,?,?,?, 'running',?,datetime('now'))`).run(execId,skill.id,opts.clientId,JSON.stringify(inputs),0);
  const outputs: Record<string,unknown> = {};
  const calls: ExecutionResult['calls'] = [];
  const ctx: ToolCtx = {clientId:opts.clientId,executionId:execId,audit:{record:e=>{
    calls.push({toolId:e.toolId,ok:e.ok,dryRun:e.dryRun,error:e.error,diff:e.diff});
    db.prepare(`INSERT INTO tool_calls (id,execution_id,tool_id,args,dry_run,ok,diff,error,created_at) VALUES (?,?,?,?,?,?,?,?,datetime('now'))`).run(randomUUID(),execId,e.toolId,JSON.stringify(e.args),e.dryRun?1:0,e.ok?1:0,e.diff?JSON.stringify(e.diff):null,e.error??null);
  }}};
  let anyDryRun = false;
  for (const step of skill.steps) {
    const tool = getTool(step.toolId);
    const resolved = resolveTemplates(step.args,{inputs,outputs});
    let validated: unknown;
    try { validated = tool.inputSchema.parse(resolved); }
    catch (error) {
      ctx.audit.record({toolId:tool.id,args:resolved,dryRun:false,ok:false,error:String(error)});
      if (!step.continueOnError) {
        db.prepare(`UPDATE executions SET status='failed',finished_at=datetime('now'),outputs=? WHERE id=?`).run(JSON.stringify(outputs),execId);
        return {id:execId,skillId:skill.id,status:'failed',dryRun:anyDryRun,outputs,calls};
      }
      continue;
    }
    if (tool.kind==='mutate' && tool.riskTier!=='T0' && tool.riskTier!=='T1' && !opts.approved) {
      const recommendationId = emitRecommendation(db,skill,{inputs,toolId:step.toolId,args:resolved,outputs,executionId:execId},opts.clientId);
      db.prepare(`UPDATE executions SET status='awaiting_approval',recommendation_id=?,finished_at=datetime('now') WHERE id=?`).run(recommendationId,execId);
      return {id:execId,skillId:skill.id,status:'awaiting_approval',dryRun:anyDryRun,outputs,calls,recommendationId};
    }
    const gate = tool.kind==='mutate' && tool.riskTier!=='T0' ? canMutate(guard,tool.id,opts.approved) : {ok:true};
    const dryRun = tool.kind==='mutate' && !gate.ok;
    if (dryRun) db.prepare(`UPDATE executions SET dry_run=1 WHERE id=?`).run(execId);
    anyDryRun ||= dryRun;
    try {
      const result = dryRun ? (tool.dryRun ? await tool.dryRun(validated as never,ctx) : {dryRun:true,blockedBy:gate.reason,args:resolved}) : await tool.invoke(validated as never,ctx);
      outputs[step.outputKey ?? step.toolId.split('.').pop()!] = result;
      ctx.audit.record({toolId:tool.id,args:resolved,dryRun,ok:true,diff:(result as {diff?:unknown})?.diff});
    } catch (error) {
      ctx.audit.record({toolId:tool.id,args:resolved,dryRun,ok:false,error:String(error)});
      if (!step.continueOnError) {
        db.prepare(`UPDATE executions SET status='failed',finished_at=datetime('now'),outputs=? WHERE id=?`).run(JSON.stringify(outputs),execId);
        return {id:execId,skillId:skill.id,status:'failed',dryRun:anyDryRun,outputs,calls};
      }
    }
  }
  db.prepare(`UPDATE executions SET status='succeeded',finished_at=datetime('now'),outputs=? WHERE id=?`).run(JSON.stringify(outputs),execId);
  return {id:execId,skillId:skill.id,status:'succeeded',dryRun:anyDryRun,outputs,calls};
}

export function resolveTemplates(args:Record<string,unknown>,scope:{inputs:Record<string,unknown>;outputs:Record<string,unknown>}):Record<string,unknown> {
  const now = new Date();
  const date = (d:Date) => d.toISOString().slice(0,10);
  const days = typeof scope.inputs.days === 'number' ? scope.inputs.days : 7;
  const dates:Record<string,string> = {today:date(now),weekAgo:date(new Date(now.getTime()-7*86400000)),daysAgo:date(new Date(now.getTime()-days*86400000)),yesterday:date(new Date(now.getTime()-86400000)),previousStart:date(new Date(now.getTime()-2*days*86400000)),previousEnd:date(new Date(now.getTime()-(days+1)*86400000)),monthAgo:date(new Date(now.getTime()-30*86400000))};
  const lookup=(path:string):unknown=>path.split('.').reduce<unknown>((v,k)=>v && typeof v==='object' ? (v as Record<string,unknown>)[k] : undefined,{inputs:scope.inputs,outputs:scope.outputs,dates});
  const walk=(v:unknown):unknown=>{
    if(typeof v==='string') {
      const exact=v.match(/^\{\{\s*([\w.]+)\s*\}\}$/);
      if(exact) return lookup(exact[1]);
      return v.replace(/\{\{\s*([\w.]+)\s*\}\}/g,(_m,p)=>{const val=lookup(p); return val===undefined?'':typeof val==='string'?val:JSON.stringify(val);});
    }
    if(Array.isArray(v)) return v.map(walk);
    if(v && typeof v==='object') return Object.fromEntries(Object.entries(v).map(([k,val])=>[k,walk(val)]));
    return v;
  };
  return walk(args) as Record<string,unknown>;
}
function emitRecommendation(db:Database.Database,skill:Skill,args:Record<string,unknown>,clientId:string):string {
  const id=`rec_${randomUUID().slice(0,8)}`;
  db.prepare(`INSERT INTO recommendations (id,skill_id,client_id,args,status,created_at) VALUES (?,?,?,?,'proposed',datetime('now'))`).run(id,skill.id,clientId,JSON.stringify(args));
  return id;
}

export async function approveRecommendation(db:Database.Database,recommendationId:string):Promise<{status:string;result?:unknown;reason?:string}> {
  const rec = db.prepare(`SELECT * FROM recommendations WHERE id=?`).get(recommendationId) as {id:string;skill_id:string;client_id:string;args:string;status:string}|undefined;
  if (!rec) return {status:'not_found'};
  if (rec.status !== 'proposed') return {status:'already_decided',reason:rec.status};
  const payload = JSON.parse(rec.args) as {toolId:string;args:Record<string,unknown>;executionId:string};
  const tool = getTool(payload.toolId);
  if (tool.kind !== 'mutate') return {status:'blocked',reason:'Only mutating tools can be approved.'};
  const guard = loadGuardrails(db,rec.client_id);
  const gate = canMutate(guard,tool.id,true);
  const ctx:ToolCtx = {clientId:rec.client_id,executionId:payload.executionId,audit:{record:e=>{
    db.prepare(`INSERT INTO tool_calls (id,execution_id,tool_id,args,dry_run,ok,diff,error,created_at) VALUES (?,?,?,?,?,?,?,?,datetime('now'))`).run(randomUUID(),payload.executionId,e.toolId,JSON.stringify(e.args),e.dryRun?1:0,e.ok?1:0,e.diff?JSON.stringify(e.diff):null,e.error??null);
  }}};
  if (!gate.ok) {
    if (gate.reason === 'global dry-run' && tool.dryRun) {
      const preview = await tool.dryRun(tool.inputSchema.parse(payload.args) as never,ctx);
      return {status:'dry_run',reason:'Global dry-run is enabled; no external change was made.',result:preview};
    }
    return {status:'blocked',reason:gate.reason};
  }
  const validated = tool.inputSchema.parse(payload.args);
  try {
    const result = await tool.invoke(validated as never,ctx);
    ctx.audit.record({toolId:tool.id,args:payload.args,dryRun:false,ok:true,diff:(result as {diff?:unknown})?.diff});
    db.prepare(`UPDATE recommendations SET status='approved',decided_at=datetime('now') WHERE id=? AND status='proposed'`).run(recommendationId);
    db.prepare(`UPDATE executions SET status='succeeded',finished_at=datetime('now'),outputs=? WHERE id=?`).run(JSON.stringify({approvedToolResult:result}),payload.executionId);
    return {status:'approved',result};
  } catch(error) {
    ctx.audit.record({toolId:tool.id,args:payload.args,dryRun:false,ok:false,error:String(error)});
    return {status:'failed',reason:String(error)};
  }
}
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/runtime/guardrails.ts`

````text
import Database from 'better-sqlite3';

export interface Guardrails {
  dailySpendCapUsd: number;
  maxBudgetChangePct: number;
  alwaysApproveToolIds: string[];
  globalDryRun: boolean;
  killSwitch: boolean;
}

const DEFAULTS: Guardrails = {
  dailySpendCapUsd: 100,
  maxBudgetChangePct: 0.2,
  alwaysApproveToolIds: [
    'wordpress.delete_page',
    'github.push_main',
    'google_ads.set_conversion_action',
  ],
  globalDryRun: true,
  killSwitch: false,
};

export function loadGuardrails(db: Database.Database, clientId: string): Guardrails {
  const row = db.prepare('SELECT guardrails FROM clients WHERE id = ?').get(clientId) as
    | { guardrails: string }
    | undefined;
  return { ...DEFAULTS, ...(row ? JSON.parse(row.guardrails) : {}) };
}

export function canMutate(g: Guardrails, toolId: string, approved = false): { ok: boolean; reason?: string } {
  if (g.killSwitch) return { ok: false, reason: 'kill switch on' };
  if (g.globalDryRun) return { ok: false, reason: 'global dry-run' };
  if (g.alwaysApproveToolIds.includes(toolId) && !approved)
    return { ok: false, reason: 'always-approve list' };
  return { ok: true };
}
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/runtime/registry.ts`

````text
import { z } from 'zod';

export interface Tool<In = unknown, Out = unknown> {
  id: string;
  kind: 'read' | 'mutate';
  riskTier: 'T0' | 'T1' | 'T2' | 'T3' | 'T4';
  inputSchema: z.ZodType<In>;
  outputSchema: z.ZodType<Out>;
  supportsDryRun: boolean;
  invoke: (args: In, ctx: ToolCtx) => Promise<Out>;
  dryRun?: (args: In, ctx: ToolCtx) => Promise<Out>;
}

export interface ToolCtx {
  clientId: string;
  executionId: string;
  audit: AuditSink;
}

export interface AuditSink {
  record(event: {
    toolId: string;
    args: unknown;
    dryRun: boolean;
    ok: boolean;
    diff?: unknown;
    error?: string;
  }): void;
}

const registry = new Map<string, Tool>();

export function registerTool<In, Out>(tool: Tool<In, Out>): void {
  registry.set(tool.id, tool as unknown as Tool);
}

export function getTool(id: string): Tool {
  const t = registry.get(id);
  if (!t) throw new Error(`Unknown tool: ${id}`);
  return t;
}

export function listTools(): Tool[] {
  return [...registry.values()];
}
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/runtime/scheduler.ts`

````text
import cron from 'node-cron';
import type Database from 'better-sqlite3';
import { runSkill, type Skill } from './executor.js';

export function startScheduler(db: Database.Database, skills: Map<string, Skill>): void {
  let ticking = false;
  cron.schedule('*/5 * * * *', async () => {
    if (ticking) return;
    ticking = true;
    try {
      const due = db.prepare(`SELECT s.client_id,s.skill_id,s.interval_minutes,c.site_url,c.telegram_chat_id
        FROM client_skill_schedules s JOIN clients c ON c.id=s.client_id
        WHERE s.enabled=1 AND c.status='active' AND s.next_run_at<=datetime('now')
        ORDER BY s.next_run_at LIMIT 25`).all() as Array<{client_id:string;skill_id:string;interval_minutes:number;site_url:string;telegram_chat_id:string}>;
      for (const item of due) {
        const skill = skills.get(item.skill_id);
        if (!skill) continue;
        try {
          const result = await runSkill(db,skill,{siteUrl:item.site_url,telegramChatId:item.telegram_chat_id},{clientId:item.client_id});
          console.log(`[scheduler] ${item.client_id}/${item.skill_id}: ${result.status}${result.dryRun?' (dry-run)':''}`);
        } catch (error) { console.error(`[scheduler] ${item.client_id}/${item.skill_id}`,error); }
        db.prepare(`UPDATE client_skill_schedules SET next_run_at=datetime('now', '+' || interval_minutes || ' minutes') WHERE client_id=? AND skill_id=?`).run(item.client_id,item.skill_id);
      }
    } finally { ticking = false; }
  });
  console.log('[scheduler] running; checks due tasks every five minutes');
}
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/skills/analytics.campaign_reporting.ts`

````text
import { z } from 'zod';
import type { Skill } from '../runtime/executor.js';
export const campaignReportingSkill: Skill = {
  id: 'analytics.campaign_reporting', agent: 'analytics', title: 'Campaign Performance Report',
  inputSchema: z.object({ siteUrl: z.string().url(), clientId: z.string().min(1), telegramChatId: z.string().default(''), days: z.number().int().min(1).max(90).default(7) }),
  steps: [
    { toolId: 'gsc.search_analytics', outputKey: 'search_analytics', args: { siteUrl: '{{inputs.siteUrl}}', startDate: '{{dates.daysAgo}}', endDate: '{{dates.yesterday}}', dimensions: ['query'], rowLimit: 50 }, continueOnError: true },
    { toolId: 'psi.audit', outputKey: 'page_speed', args: { url: '{{inputs.siteUrl}}', strategy: 'mobile' }, continueOnError: true },
    { toolId: 'llm.generate', outputKey: 'report', args: { system: 'You are a data analyst. Produce a concise executive report with reporting period, measured observations, wins, losses, limitations and three prioritised next steps. Clearly label missing data. Do not invent spend, conversions, revenue or campaign metrics that are not in the input.', prompt: 'Reporting window: {{inputs.days}} days.\nSearch Console data: {{search_analytics}}\nPageSpeed data: {{page_speed}}', maxTokens: 1800 } },
    { toolId: 'storage.write_report', args: { clientId: '{{inputs.clientId}}', kind: 'campaign-performance', format: 'md', content: '{{report.text}}' } },
    { toolId: 'telegram.notify', args: { chatId: '{{inputs.telegramChatId}}', text: '<b>Campaign report is ready.</b> Open the Biko reports folder to review.' }, continueOnError: true },
  ], emitsRecommendation: false,
};
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/skills/analytics.weekly_report.ts`

````text
import { z } from 'zod';
import type { Skill } from '../runtime/executor.js';

export const weeklyReportSkill: Skill = {
  id: 'analytics.weekly_report',
  agent: 'analytics',
  title: 'Weekly performance report',
  inputSchema: z.object({
    siteUrl: z.string(),
    telegramChatId: z.string(),
    days: z.number().int().min(1).max(90).default(7),
  }),
  steps: [
    {
      toolId: 'gsc.search_analytics',
      outputKey: 'current_search',
      args: {
        siteUrl: '{{inputs.siteUrl}}',
        startDate: '{{dates.daysAgo}}',
        endDate: '{{dates.yesterday}}',
        dimensions: ['query'],
        rowLimit: 50,
      },
    },
    {
      toolId: 'gsc.search_analytics',
      outputKey: 'previous_search',
      args: {
        siteUrl: '{{inputs.siteUrl}}',
        startDate: '{{dates.previousStart}}',
        endDate: '{{dates.previousEnd}}',
        dimensions: ['query'],
        rowLimit: 50,
      },
    },
    {
      toolId: 'psi.audit',
      args: { url: '{{inputs.siteUrl}}', strategy: 'mobile' },
      continueOnError: true,
    },
    {
      toolId: 'llm.generate',
      args: {
        system:
          'You are a senior SEO analyst. Produce a concise weekly report in HTML (<h2>, <ul>, <p> only). Compare the current period with the previous period of equal length. Include: top 5 winning queries, top 5 declining queries, key opportunities, and a 3-item action list. Cite the numbers; do not invent changes where a query is missing from one period.',
        prompt: `Current period:\n{{current_search}}\n\nPrevious period:\n{{previous_search}}\n\nPageSpeed:\n{{audit}}\n\nWindow: last {{inputs.days}} days.`,
      },
    },
    {
      toolId: 'storage.write_report',
      args: {
        clientId: '{{inputs.siteUrl}}',
        kind: 'weekly-seo',
        format: 'html',
        content: '{{generate.text}}',
      },
    },
    {
      toolId: 'telegram.notify',
      args: {
        chatId: '{{inputs.telegramChatId}}',
        text: '<b>Weekly SEO report ready</b>\nSaved to <code>reports/</code>. Open on web to review.',
      },
      continueOnError: true,
    },
  ],
  emitsRecommendation: false,
};
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/skills/content.ad_copy.ts`

````text
import { z } from 'zod';
import type { Skill } from '../runtime/executor.js';
export const adCopySkill: Skill = {
  id: 'content.ad_copy', agent: 'content', title: 'Generate Ad and Email Copy',
  inputSchema: z.object({ clientId: z.string().min(1), product: z.string().min(2), audience: z.string().default('Prospective customers'), offer: z.string().default(''), tone: z.string().default('professional') }),
  steps: [
    { toolId: 'llm.generate', outputKey: 'copy', args: { system: 'You are a direct-response copywriter. Return valid JSON with meta_ads (array of 5 objects with headline, primary_text, CTA), google_ads (array of 5 objects with headline, description), and email (subject, preview_text, body). Respect platform constraints, do not invent product claims, and use only supplied offer details.', prompt: 'Product: {{inputs.product}}\nAudience: {{inputs.audience}}\nOffer: {{inputs.offer}}\nTone: {{inputs.tone}}', maxTokens: 2400, json: true } },
    { toolId: 'storage.write_report', args: { clientId: '{{inputs.clientId}}', kind: 'ad-email-copy', format: 'md', content: '{{copy.text}}' } },
  ], emitsRecommendation: false,
};
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/skills/content.blog_draft.ts`

````text
import { z } from 'zod';
import type { Skill } from '../runtime/executor.js';

export const blogDraftSkill: Skill = {
  id: 'content.blog_draft',
  agent: 'content',
  title: 'Blog post drafting',
  inputSchema: z.object({
    siteUrl: z.string(),
    telegramChatId: z.string(),
    topic: z.string().optional(),
  }),
  steps: [
    {
      toolId: 'gsc.search_analytics',
      args: {
        siteUrl: '{{inputs.siteUrl}}',
        startDate: '{{dates.monthAgo}}',
        endDate: '{{dates.today}}',
        dimensions: ['query'],
        rowLimit: 200,
      },
      continueOnError: true,
    },
    {
      toolId: 'llm.generate',
      args: {
        system:
          'You are a content strategist. Pick the single highest-opportunity query from GSC data (high impressions, low clicks, rank 8–20). Write a 1200-word blog draft with H1/H2 structure, target keyword, meta description, and 5 internal-link suggestions. Output markdown only.',
        prompt: `Topic override: {{inputs.topic}}\nGSC queries:\n{{search_analytics}}`,
        maxTokens: 3500,
      },
    },
    {
      toolId: 'storage.write_report',
      args: {
        clientId: '{{inputs.siteUrl}}',
        kind: 'blog-draft',
        format: 'md',
        content: '{{generate.text}}',
      },
    },
    {
      toolId: 'telegram.notify',
      args: {
        chatId: '{{inputs.telegramChatId}}',
        text: '<b>Blog draft ready</b>\nOpen <code>reports/&lt;site&gt;/blog-draft-*.md</code> to review. Copy to WordPress when happy.',
      },
      continueOnError: true,
    },
  ],
  emitsRecommendation: false,
};
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/skills/seo.crawl_audit.ts`

````text
import { z } from 'zod';
import type { Skill } from '../runtime/executor.js';

export const crawlAuditSkill: Skill = {
  id: 'seo.crawl_audit',
  agent: 'seo',
  title: 'Technical crawl & error audit',
  inputSchema: z.object({
    siteUrl: z.string(),
    telegramChatId: z.string(),
    maxUrls: z.number().default(200),
  }),
  steps: [
    {
      toolId: 'crawler.crawl',
      args: { siteUrl: '{{inputs.siteUrl}}', maxUrls: '{{inputs.maxUrls}}', maxDepth: 2 },
    },
    {
      toolId: 'llm.generate',
      args: {
        system:
          'You are a technical SEO auditor. Return ONLY valid JSON matching: {"summary":string,"brokenLinks":[{"from":string,"to":string,"status":number}],"missingMeta":[{"url":string,"issue":string}],"actions":[string]}. Be precise — only facts in the input.',
        prompt: `Crawl result:\n{{crawl}}`,
        json: true,
      },
    },
    {
      toolId: 'storage.write_report',
      args: {
        clientId: '{{inputs.siteUrl}}',
        kind: 'crawl-audit',
        format: 'html',
        content: '<pre>{{generate.text}}</pre>',
      },
    },
    {
      toolId: 'telegram.notify',
      args: {
        chatId: '{{inputs.telegramChatId}}',
        text: '<b>SEO crawl audit ready</b>\nBroken links and missing meta found. Open web to review.',
      },
      continueOnError: true,
    },
  ],
  emitsRecommendation: false,
};
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/skills/seo.fix_broken_links.ts`

````text
import { z } from 'zod';
import type { Skill } from '../runtime/executor.js';

export const fixBrokenLinksSkill: Skill = {
  id: 'seo.broken_links_fix',
  agent: 'seo',
  title: 'Fix broken internal links',
  inputSchema: z.object({
    siteUrl: z.string(),
    telegramChatId: z.string(),
    maxUrls: z.number().default(200),
  }),
  steps: [
    {
      toolId: 'crawler.crawl',
      args: { siteUrl: '{{inputs.siteUrl}}', maxUrls: '{{inputs.maxUrls}}', maxDepth: 2 },
    },
    {
      toolId: 'llm.generate',
      args: {
        system:
          'Generate a redirect map (301) for broken internal links. Use only relative paths beginning with / for both from and to; never invent external domains. Choose destinations only from the supplied live pages. Return ONLY JSON: {"redirects":[{"from":string,"to":string}],"confidence":number,"notes":string}. Pick the closest matching live URL by path similarity. If unsure, set confidence <0.6.',
        prompt: `Broken links:\n{{crawl.brokenLinks}}\nLive pages:\n{{crawl.pages}}`,
        json: true,
      },
    },
    {
      // This step is a MUTATION → T2, so the runtime emits an approval request here.
      toolId: 'github.commit_redirects',
      args: {
        siteUrl: '{{inputs.siteUrl}}',
        allowedPages: '{{crawl.pages}}',
        brokenLinks: '{{crawl.brokenLinks}}',
        redirects: '{{generate.text}}',
        branch: 'seo/auto-redirects-{{dates.today}}',
        title: 'SEO: add 301 redirects for broken internal links',
      },
    },
    {
      toolId: 'telegram.notify',
      args: {
        chatId: '{{inputs.telegramChatId}}',
        text: '<b>Redirect PR opened</b>\nReview and merge in GitHub when ready.',
      },
      continueOnError: true,
    },
  ],
  emitsRecommendation: true,
};
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/skills/strategy.audience_research.ts`

````text
import { z } from 'zod';
import type { Skill } from '../runtime/executor.js';
export const audienceResearchSkill: Skill = {
  id: 'strategy.audience_research', agent: 'strategy', title: 'Audience and Persona Research',
  inputSchema: z.object({ clientId: z.string().min(1), niche: z.string().min(2), competitorName: z.string().default(''), country: z.string().length(2).default('US') }),
  steps: [
    { toolId: 'spy.meta_ads', outputKey: 'meta_ads', args: { competitorName: '{{inputs.competitorName}}', country: '{{inputs.country}}', limit: 10 }, continueOnError: true },
    { toolId: 'llm.generate', outputKey: 'research', args: { system: 'You are an audience researcher. Produce three clearly labelled audience persona hypotheses with needs, jobs-to-be-done, pain points, desired outcomes, objections, content interests and channel hypotheses. Distinguish observed evidence from assumptions. Do not infer sensitive personal attributes or present guesses as verified demographics.', prompt: 'Niche: {{inputs.niche}}\nCompetitor public ad evidence: {{meta_ads}}', maxTokens: 2200 } },
    { toolId: 'storage.write_report', args: { clientId: '{{inputs.clientId}}', kind: 'audience-research', format: 'md', content: '{{research.text}}' } },
  ], emitsRecommendation: false,
};
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/skills/strategy.campaign_brief.ts`

````text
import { z } from 'zod';
import type { Skill } from '../runtime/executor.js';
export const campaignBriefSkill: Skill = {
  id: 'strategy.campaign_brief', agent: 'strategy', title: 'Generate Campaign Brief',
  inputSchema: z.object({ clientId: z.string().min(1), campaignGoal: z.string().min(5), competitorName: z.string().min(1), competitorDomain: z.string().min(3), country: z.string().length(2).default('US') }),
  steps: [
    { toolId: 'spy.meta_ads', outputKey: 'meta_ads', args: { competitorName: '{{inputs.competitorName}}', country: '{{inputs.country}}', limit: 10 }, continueOnError: true },
    { toolId: 'spy.google_ads', outputKey: 'google_ads', args: { domain: '{{inputs.competitorDomain}}', limit: 10 }, continueOnError: true },
    { toolId: 'llm.generate', outputKey: 'brief', args: { system: 'You are a senior marketing strategist. Create a markdown campaign brief with Objective, audience hypotheses, messaging pillars, channel mix, measurement plan, risks and three original ad concepts. Separate observed competitor evidence from your own strategic inference. If competitor data is unavailable, say so; never invent it.', prompt: 'Campaign goal: {{inputs.campaignGoal}}\nCompetitor Meta evidence: {{meta_ads}}\nCompetitor Google evidence: {{google_ads}}', maxTokens: 2400 } },
    { toolId: 'storage.write_report', args: { clientId: '{{inputs.clientId}}', kind: 'campaign-brief', format: 'md', content: '{{brief.text}}' } },
  ], emitsRecommendation: false,
};
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/skills/strategy.content_calendar.ts`

````text
import { z } from 'zod';
import type { Skill } from '../runtime/executor.js';
export const contentCalendarSkill: Skill = {
  id: 'strategy.content_calendar', agent: 'content', title: 'Generate 30-Day Content Calendar',
  inputSchema: z.object({ clientId: z.string().min(1), industry: z.string().min(2), brandName: z.string().default(''), platforms: z.array(z.string()).default(['Instagram','LinkedIn']), audience: z.string().default(''), pillars: z.array(z.string()).default([]), startDate: z.string().default('') }),
  steps: [
    { toolId: 'llm.generate', outputKey: 'calendar', args: { system: 'Return valid JSON only: {"calendar":[{"date":"YYYY-MM-DD or Day N","platform":"...","topic":"...","format":"...","hook":"...","CTA":"...","pillar":"..."}]}. Create a balanced 30-day calendar across the requested platforms. Avoid claiming current news unless verified. Include practical variety and do not schedule every platform every day.', prompt: 'Brand: {{inputs.brandName}}\nIndustry: {{inputs.industry}}\nAudience: {{inputs.audience}}\nPlatforms: {{inputs.platforms}}\nContent pillars: {{inputs.pillars}}\nStart date: {{inputs.startDate}}', maxTokens: 3000, json: true } },
    { toolId: 'storage.write_report', args: { clientId: '{{inputs.clientId}}', kind: '30-day-content-calendar', format: 'md', content: '{{calendar.text}}' } },
  ], emitsRecommendation: false,
};
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/studio/server.ts`

````text
import express from 'express'; import cors from 'cors'; import multer from 'multer'; import path from 'node:path'; import fs from 'node:fs/promises'; import type Database from 'better-sqlite3'; import {Studio} from './service.js';
export function startStudioServer(db:Database.Database, port=Number(process.env.PORT||8787)){
 const app=express(), studio=new Studio(db,process.env.DATA_DIR||'./data'); const upload=multer({dest:process.env.UPLOAD_DIR||'./uploads',limits:{fileSize:30*1024*1024}});
 app.use(cors());app.use(express.json({limit:'15mb'}));app.use(express.static(path.resolve('src/web')));
 app.get('/api/health',(_q,r)=>r.json({ok:true,service:'Biko AI Marketing Studio',internetResearch:!!process.env.BRAVE_SEARCH_API_KEY,ai:!!process.env.OPENAI_API_KEY,video:!!process.env.REPLICATE_API_TOKEN}));
 app.get('/api/brands',(_q,r)=>r.json(studio.brands()));app.post('/api/brands',(q,r)=>{try{r.json(studio.saveBrand(q.body));}catch(e:any){r.status(400).json({error:e.message});}});
 app.get('/api/content',(_q,r)=>r.json(studio.list()));
 app.get('/api/video/:id',async(q,r)=>{try{const row:any=(db.prepare('SELECT metadata FROM content_items WHERE id=? AND kind=\'video\'').get(q.params.id));if(!row)return r.status(404).json({error:'Video job not found'});const meta=JSON.parse(row.metadata||'{}');if(!meta.pollUrl)return r.json(meta);const token=process.env.REPLICATE_API_TOKEN;if(!token)return r.status(400).json({error:'REPLICATE_API_TOKEN is not configured'});const response=await fetch(meta.pollUrl,{headers:{Authorization:`Token ${token}`}});const data:any=await response.json();if(!response.ok)return r.status(response.status).json({error:data.detail||'Video status lookup failed'});const updated={...meta,status:data.status,urls:data.output||meta.urls,error:data.error||null};db.prepare('UPDATE content_items SET metadata=?,updated_at=CURRENT_TIMESTAMP WHERE id=?').run(JSON.stringify(updated),q.params.id);r.json(updated);}catch(e:any){r.status(400).json({error:e.message});}});app.post('/api/content',async(q,r)=>{try{r.json(await studio.create(q.body.kind,q.body.prompt,q.body.brandId,q.body.options||{}));}catch(e:any){r.status(400).json({error:e.message});}});
 app.put('/api/content/:id',(q,r)=>{try{r.json(studio.update(q.params.id,q.body.body,q.body.title));}catch(e:any){r.status(400).json({error:e.message});}});
 app.post('/api/content/:id/feedback',(q,r)=>{try{r.json(studio.feedback(q.params.id,q.body.brandId,q.body.rating,q.body.feedback));}catch(e:any){r.status(400).json({error:e.message});}});
 app.post('/api/research',async(q,r)=>{try{r.json(await studio.researchBrief(q.body.query,q.body.brandId));}catch(e:any){r.status(400).json({error:e.message});}});
 app.post('/api/remember',async(q,r)=>{try{r.json(await studio.remember(q.body.brandId,q.body.kind||'preference',q.body.content));}catch(e:any){r.status(400).json({error:e.message});}});
 app.post('/api/upload',upload.single('file'),async(q:any,r)=>{if(!q.file)return r.status(400).json({error:'No file'});r.json({filename:q.file.originalname,path:q.file.path,mimetype:q.file.mimetype,size:q.file.size});});
 app.get('/media/:name',async(q,r)=>{const file=path.resolve(process.env.DATA_DIR||'./data',path.basename(q.params.name));try{await fs.access(file);r.sendFile(file);}catch{r.status(404).end();}});
 const server=app.listen(port,()=>console.log(`[studio] http://localhost:${port}`));return {app,server,studio};
}
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/studio/service.ts`

````text
import type Database from 'better-sqlite3';
import { randomUUID } from 'node:crypto';
import fs from 'node:fs/promises';
import path from 'node:path';

const json = (v: unknown) => JSON.stringify(v ?? {});
const api = async (url:string, key:string, body:unknown, headers:Record<string,string>={}) => {
  const r=await fetch(url,{method:'POST',headers:{'content-type':'application/json','authorization':`Bearer ${key}`,...headers},body:JSON.stringify(body)});
  const t=await r.text(); if(!r.ok) throw new Error(`Provider error ${r.status}: ${t.slice(0,700)}`); return t?JSON.parse(t):{};
};
export class Studio {
  constructor(private db:Database.Database, private dataDir:string) {
    db.exec(`CREATE TABLE IF NOT EXISTS brand_profiles(id TEXT PRIMARY KEY,name TEXT NOT NULL,website TEXT,voice TEXT, audience TEXT, products TEXT, pillars TEXT, rules TEXT, updated_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS ai_memories(id TEXT PRIMARY KEY,brand_id TEXT,kind TEXT,content TEXT,weight INTEGER DEFAULT 1,created_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS content_items(id TEXT PRIMARY KEY,brand_id TEXT,kind TEXT,title TEXT,body TEXT,metadata TEXT,status TEXT DEFAULT 'draft',created_at TEXT DEFAULT CURRENT_TIMESTAMP,updated_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS content_feedback(id TEXT PRIMARY KEY,content_id TEXT,brand_id TEXT,rating INTEGER,feedback TEXT,created_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS research_cache(id TEXT PRIMARY KEY,query TEXT,result TEXT,created_at TEXT DEFAULT CURRENT_TIMESTAMP);`);
  }
  async ai(prompt:string, system='You are Biko Market AI, an expert marketing strategist and creative producer.', brandId?:string) {
    const key=process.env.OPENAI_API_KEY; if(!key) throw new Error('Set OPENAI_API_KEY to enable the built-in AI.');
    const brand=brandId?this.db.prepare('SELECT * FROM brand_profiles WHERE id=?').get(brandId) as any:undefined;
    const memories=brandId?this.db.prepare('SELECT kind,content FROM ai_memories WHERE brand_id=? ORDER BY weight DESC,created_at DESC LIMIT 18').all(brandId) as any[]:[];
    const feedback=brandId?this.db.prepare('SELECT feedback,rating FROM content_feedback WHERE brand_id=? ORDER BY created_at DESC LIMIT 10').all(brandId) as any[]:[];
    const context=[brand?`BRAND PROFILE: ${json(brand)}`:'',memories.length?`LEARNED BRAND MEMORY: ${json(memories)}`:'',feedback.length?`RECENT USER FEEDBACK: ${json(feedback)}`:''].filter(Boolean).join('\n');
    const out=await api(process.env.OPENAI_BASE_URL||'https://api.openai.com/v1/chat/completions',key,{model:process.env.OPENAI_MODEL||'gpt-4.1-mini',temperature:0.7,messages:[{role:'system',content:system+'\nUse the brand profile and learned preferences. Never invent factual product claims. '+context},{role:'user',content:prompt}]});
    return out.choices?.[0]?.message?.content ?? '';
  }
  saveBrand(input:any) { const id=input.id||randomUUID(); this.db.prepare(`INSERT INTO brand_profiles(id,name,website,voice,audience,products,pillars,rules,updated_at) VALUES(?,?,?,?,?,?,?,?,CURRENT_TIMESTAMP) ON CONFLICT(id) DO UPDATE SET name=excluded.name,website=excluded.website,voice=excluded.voice,audience=excluded.audience,products=excluded.products,pillars=excluded.pillars,rules=excluded.rules,updated_at=CURRENT_TIMESTAMP`).run(id,input.name,input.website||'',input.voice||'',input.audience||'',json(input.products),json(input.pillars),json(input.rules)); return this.db.prepare('SELECT * FROM brand_profiles WHERE id=?').get(id); }
  brands(){return this.db.prepare('SELECT * FROM brand_profiles ORDER BY name').all();}
  async remember(brandId:string, kind:string, content:string){const id=randomUUID();this.db.prepare('INSERT INTO ai_memories(id,brand_id,kind,content) VALUES(?,?,?,?)').run(id,brandId,kind,content);return {id};}
  async create(kind:string, prompt:string, brandId?:string, options:any={}) {
    const id=randomUUID(); let body=''; let meta:any={};
    if(['copy','caption','script','blog','strategy','calendar','writeon'].includes(kind)) body=await this.ai(prompt,`You are a senior creative agency team. Produce polished, ready-to-use ${kind} content. Return clean formatted text, no fake claims.`,brandId);
    else if(kind==='image') {const key=process.env.OPENAI_API_KEY;if(!key)throw new Error('Set OPENAI_API_KEY for image generation.');const r=await api('https://api.openai.com/v1/images/generations',key,{model:process.env.OPENAI_IMAGE_MODEL||'gpt-image-1',prompt,size:options.size||'1024x1024',n:1});if(r.data?.[0]?.b64_json){await fs.mkdir(this.dataDir,{recursive:true});const imageFile=path.join(this.dataDir,`${id}.png`);await fs.writeFile(imageFile,Buffer.from(r.data[0].b64_json,'base64'));meta={file:`/media/${id}.png`};}else{meta={url:r.data?.[0]?.url};}body='Image generated';}
    else if(kind==='audio') {const key=process.env.OPENAI_API_KEY;if(!key)throw new Error('Set OPENAI_API_KEY for audio generation.');const r=await fetch('https://api.openai.com/v1/audio/speech',{method:'POST',headers:{authorization:`Bearer ${key}`,'content-type':'application/json'},body:JSON.stringify({model:process.env.OPENAI_TTS_MODEL||'gpt-4o-mini-tts',voice:options.voice||'alloy',input:prompt,format:'mp3'})});if(!r.ok)throw new Error(`TTS failed ${r.status}: ${(await r.text()).slice(0,500)}`);const buf=Buffer.from(await r.arrayBuffer());const file=path.join(this.dataDir,`${id}.mp3`);await fs.mkdir(this.dataDir,{recursive:true});await fs.writeFile(file,buf);meta={file:`/media/${id}.mp3`};body='Audio generated';}
    else if(kind==='video') {const key=process.env.REPLICATE_API_TOKEN;if(!key)throw new Error('Set REPLICATE_API_TOKEN and REPLICATE_VIDEO_MODEL (owner/name) for video generation.');const model=process.env.REPLICATE_VIDEO_MODEL;if(!model)throw new Error('Set REPLICATE_VIDEO_MODEL (owner/name).');const r=await api(`https://api.replicate.com/v1/models/${model}/predictions`,key,{input:{prompt,duration:options.duration||5,aspect_ratio:options.aspect_ratio||'9:16'}},{'Prefer':'wait','authorization':`Token ${key}`});meta={predictionId:r.id,status:r.status,urls:r.output||null,pollUrl:r.urls?.get||null};body='Video generation submitted';}
    else throw new Error('Unsupported content type');
    this.db.prepare('INSERT INTO content_items(id,brand_id,kind,title,body,metadata) VALUES(?,?,?,?,?,?)').run(id,brandId||null,kind,options.title||`${kind} draft`,body,json(meta));return this.db.prepare('SELECT * FROM content_items WHERE id=?').get(id);
  }
  list(){return this.db.prepare('SELECT * FROM content_items ORDER BY created_at DESC LIMIT 100').all();}
  update(id:string,body:string,title?:string){this.db.prepare('UPDATE content_items SET body=?,title=COALESCE(?,title),updated_at=CURRENT_TIMESTAMP WHERE id=?').run(body,title||null,id);return this.db.prepare('SELECT * FROM content_items WHERE id=?').get(id);}
  feedback(contentId:string,brandId:string,rating:number,feedback:string){this.db.prepare('INSERT INTO content_feedback(id,content_id,brand_id,rating,feedback) VALUES(?,?,?,?,?)').run(randomUUID(),contentId,brandId,rating,feedback);if(feedback.trim())this.db.prepare('INSERT INTO ai_memories(id,brand_id,kind,content,weight) VALUES(?,?,?,?,?)').run(randomUUID(),brandId,'user_feedback',feedback,Math.max(1,rating));return {saved:true,learned:true};}
  async research(query:string){const key=process.env.BRAVE_SEARCH_API_KEY;if(!key)throw new Error('Set BRAVE_SEARCH_API_KEY to enable live web research.');const r=await fetch(`https://api.search.brave.com/res/v1/web/search?q=${encodeURIComponent(query)}&count=8`,{headers:{'X-Subscription-Token':key,Accept:'application/json'}});if(!r.ok)throw new Error(`Web search failed ${r.status}: ${(await r.text()).slice(0,500)}`);const data:any=await r.json();const results=(data.web?.results||[]).map((x:any)=>({title:x.title,url:x.url,description:x.description}));this.db.prepare('INSERT INTO research_cache(id,query,result) VALUES(?,?,?)').run(randomUUID(),query,json(results));return results;}
  async researchBrief(query:string,brandId?:string){const results=await this.research(query);const brief=await this.ai(`Research question: ${query}
Use only these live web search results as evidence. Cite source URLs inline and flag gaps.
${json(results)}`,'You are a research analyst. Separate sourced facts from inference.',brandId);return {results,brief};}
}
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/taxonomy/schema.ts`

````text
import { z } from 'zod';

export const MarketingTaskSchema = z.object({
  id: z.string().regex(/^[a-z0-9][a-z0-9._-]+$/),
  discipline: z.enum(['strategy','brand','content','social','paid_media','seo','website','lead_generation','community','email_crm','analytics','research']),
  title: z.string().min(3), description: z.string().min(10), cadence: z.enum(['daily','weekly','monthly','quarterly','on_demand']),
  skillId: z.string().optional(), defaultRiskTier: z.enum(['T0','T1','T2','T3','T4']), enabled: z.boolean().default(true),
});
export const MarketingTaxonomySchema = z.object({ version: z.string(), tasks: z.array(MarketingTaskSchema) });
export type MarketingTask = z.infer<typeof MarketingTaskSchema>;
export type MarketingTaxonomy = z.infer<typeof MarketingTaxonomySchema>;

/** Load and validate the versioned 138-task catalogue supplied by the product owner. */
export function validateFullTaxonomy(input: unknown): MarketingTaxonomy {
  const parsed = MarketingTaxonomySchema.parse(input);
  if (parsed.tasks.length !== 138) throw new Error(`Expected 138 task definitions; received ${parsed.tasks.length}. Do not report full taxonomy coverage until all tasks are supplied.`);
  const ids = new Set<string>();
  for (const task of parsed.tasks) {
    if (ids.has(task.id)) throw new Error(`Duplicate taxonomy task ID: ${task.id}`);
    ids.add(task.id);
  }
  return parsed;
}
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/tools/audit.ts`

````text
import { writeFile, mkdir } from 'node:fs/promises';
import { join } from 'node:path';
import { z } from 'zod';
import { registerTool } from '../runtime/registry.js';

registerTool({
  id: 'storage.write_report',
  kind: 'mutate',
  riskTier: 'T0',
  supportsDryRun: false,
  inputSchema: z.object({
    clientId: z.string(),
    kind: z.string(),
    format: z.enum(['html', 'md']).default('html'),
    content: z.string(),
  }),
  outputSchema: z.object({ path: z.string() }),
  async invoke(args) {
    const safeClient = args.clientId.replace(/[^a-zA-Z0-9._-]/g, '_').slice(0, 80) || 'default';
    const dir = join(process.env.REPORTS_DIR ?? join(process.cwd(), 'reports'), safeClient);
    await mkdir(dir, { recursive: true });
    const filename = `${args.kind}-${new Date().toISOString().slice(0, 10)}.${args.format}`;
    const path = join(dir, filename);
    await writeFile(path, args.content, 'utf8');
    return { path };
  },
});

registerTool({
  id: 'telegram.notify',
  kind: 'mutate',
  riskTier: 'T0',
  supportsDryRun: false,
  inputSchema: z.object({ text: z.string(), chatId: z.string() }),
  outputSchema: z.object({ ok: z.boolean() }),
  async invoke(args) {
    const token = process.env.BOT_TOKEN;
    if (!token) throw new Error('BOT_TOKEN is not configured. Telegram notification skipped.');
    const res = await fetch(`https://api.telegram.org/bot${token}/sendMessage`, {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ chat_id: args.chatId, text: args.text, parse_mode: 'HTML' }),
    });
    if (!res.ok) throw new Error(`Telegram ${res.status}: ${await res.text()}`);
    const payload = await res.json() as {ok?:boolean};
    return { ok: payload.ok === true };
  },
});
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/tools/competitor.ts`

````text
import { z } from 'zod';
import { chromium } from 'playwright';
import { registerTool } from '../runtime/registry.js';

const AdSchema = z.object({ text: z.string(), startDate: z.string().optional(), sourceUrl: z.string().url() });
const MetaInput = z.object({ competitorName: z.string().min(1).max(160), country: z.string().length(2).default('US'), limit: z.number().int().min(1).max(30).default(10) });
const GoogleInput = z.object({ domain: z.string().min(1).max(253), limit: z.number().int().min(1).max(30).default(10) });

async function extractPublicText(url: string, limit: number): Promise<string[]> {
  const browser = await chromium.launch({ headless: true });
  try {
    const page = await browser.newPage({ userAgent: 'BikoPublicResearchBot/1.0 (+configure-contact-before-production)' });
    await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 30000 });
    await page.waitForTimeout(1500);
    const body = await page.locator('body').innerText({ timeout: 10000 });
    return body.split('\n').map(s => s.trim()).filter(s => s.length > 25).slice(0, limit);
  } finally { await browser.close(); }
}

registerTool({
  id: 'spy.meta_ads', kind: 'read', riskTier: 'T0', supportsDryRun: false,
  inputSchema: MetaInput,
  outputSchema: z.object({ ads: z.array(AdSchema), sourceUrl: z.string().url(), extractedAt: z.string(), note: z.string() }),
  async invoke(args) {
    const q = encodeURIComponent(args.competitorName);
    const url = `https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=${encodeURIComponent(args.country)}&q=${q}&search_type=keyword_unordered`;
    const lines = await extractPublicText(url, args.limit * 8);
    const candidates = lines.filter(line => /sponsored|learn more|shop now|sign up|send message|ad library/i.test(line));
    if (!candidates.length) throw new Error('Meta Ad Library did not expose extractable public ad text. The page may require interaction, block automation, or have no matching ads; no sample data was substituted.');
    const ads = candidates.slice(0, args.limit).map(text => ({ text, sourceUrl: url }));
    return { ads, sourceUrl: url, extractedAt: new Date().toISOString(), note: 'Public page text only; verify individual ads in Meta Ad Library before making decisions.' };
  },
});

registerTool({
  id: 'spy.google_ads', kind: 'read', riskTier: 'T0', supportsDryRun: false,
  inputSchema: GoogleInput,
  outputSchema: z.object({ adCopy: z.array(z.string()), sourceUrl: z.string().url(), extractedAt: z.string(), note: z.string() }),
  async invoke(args) {
    const domain = args.domain.replace(/^https?:\/\//, '').split('/')[0];
    if (!domain || !domain.includes('.')) throw new Error('Provide a valid competitor domain.');
    const url = `https://adstransparency.google.com/?region=anywhere&domain=${encodeURIComponent(domain)}`;
    const lines = await extractPublicText(url, args.limit * 10);
    const adCopy = lines.filter(line => line.length >= 20 && !/google ads transparency|sign in|privacy|terms of service/i.test(line)).slice(0, args.limit);
    if (!adCopy.length) throw new Error('Google Ads Transparency did not expose extractable ad text for this domain. No placeholder copy was returned.');
    return { adCopy, sourceUrl: url, extractedAt: new Date().toISOString(), note: 'Extraction is best-effort; confirm ad details and dates on the source page.' };
  },
});

registerTool({
  id: 'spy.wayback', kind: 'read', riskTier: 'T0', supportsDryRun: false,
  inputSchema: z.object({ url: z.string().url() }),
  outputSchema: z.object({ snapshots: z.array(z.string().url()), timestamp: z.string().optional(), available: z.boolean() }),
  async invoke(args) {
    const endpoint = `https://archive.org/wayback/available?url=${encodeURIComponent(args.url)}`;
    const response = await fetch(endpoint, { headers: { 'accept': 'application/json' } });
    if (!response.ok) throw new Error(`Wayback API returned ${response.status}`);
    const payload = await response.json() as { archived_snapshots?: { closest?: { url?: string; timestamp?: string; available?: boolean } } };
    const closest = payload.archived_snapshots?.closest;
    const snapshots = closest?.url ? [closest.url] : [];
    return { snapshots, timestamp: closest?.timestamp, available: closest?.available === true };
  },
});
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/tools/crawler.ts`

````text
import { z } from 'zod';
import { registerTool } from '../runtime/registry.js';

function extractLinks(html: string, base: string): string[] {
  const re = /href=["']([^"']+)["']/g;
  const out: string[] = [];
  let m: RegExpExecArray | null;
  while ((m = re.exec(html)) !== null) {
    try { out.push(new URL(m[1], base).href); } catch { /* skip */ }
  }
  return out;
}

registerTool({
  id: 'crawler.crawl',
  kind: 'read',
  riskTier: 'T1',
  supportsDryRun: false,
  inputSchema: z.object({
    siteUrl: z.string().url(),
    maxUrls: z.number().int().min(1).max(500).default(200),
    maxDepth: z.number().int().min(0).max(5).default(2),
  }),
  outputSchema: z.object({
    pages: z.array(z.object({
      url: z.string(),
      status: z.number(),
      title: z.string().nullable(),
      metaDescription: z.string().nullable(),
      h1Count: z.number(),
    })),
    brokenLinks: z.array(z.object({
      from: z.string(),
      to: z.string(),
      status: z.number(),
    })),
  }),
  async invoke(args) {
    const start = new URL(args.siteUrl);
    if (!['http:', 'https:'].includes(start.protocol)) throw new Error('Crawler only supports public HTTP/HTTPS sites.');
    const origin = start.origin;
    const seen = new Set<string>();
    const queue: Array<{ url: string; depth: number; from: string }> = [{ url: args.siteUrl, depth: 0, from: args.siteUrl }];
    const pages: Array<{ url: string; status: number; title: string | null; metaDescription: string | null; h1Count: number }> = [];
    const broken: Array<{ from: string; to: string; status: number }> = [];

    while (queue.length && pages.length < args.maxUrls) {
      const { url, depth, from } = queue.shift()!;
      if (seen.has(url)) continue;
      seen.add(url);
      try {
        const res = await fetch(url, { redirect: 'follow', signal: AbortSignal.timeout(12000), headers: { 'user-agent': 'BikoBot/1.0' } });
        const html = res.headers.get('content-type')?.includes('text/html') ? await res.text() : '';
        const title = html.match(/<title[^>]*>([^<]*)<\/title>/i)?.[1]?.trim() ?? null;
        const desc = html.match(/<meta[^>]+name=["']description["'][^>]+content=["']([^"']+)["']/i)?.[1] ?? null;
        const h1Count = (html.match(/<h1[\s>]/gi) ?? []).length;
        pages.push({ url, status: res.status, title, metaDescription: desc, h1Count });

        if (res.status >= 400) broken.push({ from, to: url, status: res.status });

        if (depth < args.maxDepth && res.ok && html) {
          for (const link of extractLinks(html, url)) {
            if (new URL(link).origin !== origin) continue;
            if (link.match(/\.(jpg|png|css|js|pdf|svg|webp)$/i)) continue;
            if (!seen.has(link)) queue.push({ url: link, depth: depth + 1, from: url });
          }
        }
      } catch (err) {
        broken.push({ from, to: url, status: 0 });
      }
    }
    return { pages, brokenLinks: broken };
  },
});
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/tools/github.ts`

````text
import { z } from 'zod';
import { registerTool } from '../runtime/registry.js';

const redirectSchema = z.object({ redirects: z.array(z.object({ from: z.string(), to: z.string() })).min(1).max(500), confidence: z.number().min(0.6).max(1), notes: z.string().optional() });
registerTool({
  id: 'github.commit_redirects', kind: 'mutate', riskTier: 'T2', supportsDryRun: true,
  inputSchema: z.object({ siteUrl: z.string().url(), allowedPages: z.array(z.object({url:z.string().url()})).default([]), brokenLinks: z.array(z.object({from:z.string(),to:z.string(),status:z.number()})).default([]), redirects: z.string(), branch: z.string().regex(/^[a-zA-Z0-9._/-]+$/), title: z.string().min(1) }),
  outputSchema: z.object({ prUrl: z.string(), dryRun: z.boolean().optional() }),
  async dryRun(args) {
    const parsed = redirectSchema.parse(JSON.parse(args.redirects));
    const livePaths = new Set(args.allowedPages.map(p => new URL(p.url).pathname));
    const brokenPaths = new Set(args.brokenLinks.map(p => new URL(p.to).pathname));
    const safe = parsed.redirects.filter(r => r.from.startsWith('/') && !r.from.startsWith('//') && r.to.startsWith('/') && !r.to.startsWith('//') && brokenPaths.has(r.from.split('?')[0]) && livePaths.has(r.to.split('?')[0]));
    return { dryRun: true, prUrl: '', diff: { branch: args.branch, redirectCount: safe.length, confidence: parsed.confidence, notes: parsed.notes, redirects: safe } } as never;
  },
  async invoke(args) {
    const owner = process.env.GITHUB_OWNER;
    const repo = process.env.GITHUB_REPO;
    const token = process.env.GITHUB_TOKEN;
    if (!owner || !repo || !token) throw new Error('Set GITHUB_OWNER, GITHUB_REPO and GITHUB_TOKEN before enabling redirect PRs.');
    const base = process.env.GITHUB_BASE_BRANCH ?? 'main';
    const branch = `${args.branch}-${Date.now()}`;
    const filePath = process.env.GITHUB_REDIRECTS_PATH ?? 'public/_redirects';
    const parsed = redirectSchema.parse(JSON.parse(args.redirects));
    const redirects = parsed.redirects;
    if (!redirects.length) throw new Error('No redirects were proposed; refusing to open an empty PR.');
    const livePaths = new Set(args.allowedPages.map(p => new URL(p.url).pathname));
    const brokenPaths = new Set(args.brokenLinks.map(p => new URL(p.to).pathname));
    for (const r of redirects) {
      if (!brokenPaths.has(r.from.split('?')[0])) throw new Error(`Redirect source was not identified as broken by the crawler: ${r.from}`);
      if (!livePaths.has(r.to.split('?')[0])) throw new Error(`Redirect target is not in the crawled live-page list: ${r.to}`);
      if (!r.from.startsWith('/') || r.from.startsWith('//') || !r.to.startsWith('/') || r.to.startsWith('//'))
        throw new Error(`Unsafe redirect path rejected: ${r.from} -> ${r.to}`);
    }
    const api = async (path: string, init: RequestInit = {}) => {
      const response = await fetch(`https://api.github.com/repos/${owner}/${repo}${path}`, {
        ...init,
        headers: { Authorization: `Bearer ${token}`, Accept: 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28', 'content-type': 'application/json', ...(init.headers ?? {}) },
      });
      if (!response.ok) throw new Error(`GitHub API ${response.status}: ${await response.text()}`);
      return response;
    };
    const baseRef = await api(`/git/ref/heads/${encodeURIComponent(base)}`).then(r => r.json()) as {object:{sha:string}};
    await api('/git/refs', { method:'POST', body:JSON.stringify({ ref:`refs/heads/${branch}`, sha:baseRef.object.sha }) });
    const contentText = redirects.map(r => `${r.from}  ${r.to}  301`).join('\n') + '\n';
    const content = Buffer.from(contentText).toString('base64');
    const existingResponse = await fetch(`https://api.github.com/repos/${owner}/${repo}/contents/${filePath.split('/').map(encodeURIComponent).join('/')}?ref=${encodeURIComponent(branch)}`, {
      headers:{Authorization:`Bearer ${token}`,Accept:'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28'}
    });
    let sha: string | undefined;
    if (existingResponse.ok) sha = ((await existingResponse.json()) as {sha:string}).sha;
    else if (existingResponse.status !== 404) throw new Error(`GitHub contents lookup ${existingResponse.status}: ${await existingResponse.text()}`);
    await api(`/contents/${filePath.split('/').map(encodeURIComponent).join('/')}`, { method:'PUT', body:JSON.stringify({ message:args.title, content, branch, ...(sha?{sha}:{}) }) });
    const pr = await api('/pulls', { method:'POST', body:JSON.stringify({ title:args.title, head:branch, base, body:'Auto-generated redirect proposal. Review every destination before merging.' }) }).then(r=>r.json()) as {html_url?:string};
    if (!pr.html_url) throw new Error('GitHub created a response without a pull request URL.');
    return { prUrl:pr.html_url };
  },
});
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/tools/gsc.ts`

````text
import { google } from 'googleapis';
import { z } from 'zod';
import { registerTool } from '../runtime/registry.js';

function auth() {
  if (!process.env.GSC_CLIENT_ID || !process.env.GSC_CLIENT_SECRET || !process.env.GSC_REFRESH_TOKEN) throw new Error('Set GSC_CLIENT_ID, GSC_CLIENT_SECRET and GSC_REFRESH_TOKEN.');
  const oauth = new google.auth.OAuth2(
    process.env.GSC_CLIENT_ID,
    process.env.GSC_CLIENT_SECRET,
  );
  oauth.setCredentials({ refresh_token: process.env.GSC_REFRESH_TOKEN });
  return oauth;
}

registerTool({
  id: 'gsc.search_analytics',
  kind: 'read',
  riskTier: 'T0',
  supportsDryRun: false,
  inputSchema: z.object({
    siteUrl: z.string(),
    startDate: z.string(),
    endDate: z.string(),
    dimensions: z.array(z.string()).default(['query']),
    rowLimit: z.number().default(100),
  }),
  outputSchema: z.object({
    rows: z.array(z.object({ keys: z.array(z.string()), clicks: z.number(), impressions: z.number(), ctr: z.number(), position: z.number() })),
  }),
  async invoke(args) {
    const sc = google.searchconsole({ version: 'v1', auth: auth() });
    const res = await sc.searchanalytics.query({
      siteUrl: args.siteUrl,
      requestBody: {
        startDate: args.startDate,
        endDate: args.endDate,
        dimensions: args.dimensions,
        rowLimit: args.rowLimit,
      },
    });
    return {
      rows: (res.data.rows ?? []).map((r) => ({
        keys: r.keys ?? [],
        clicks: r.clicks ?? 0,
        impressions: r.impressions ?? 0,
        ctr: r.ctr ?? 0,
        position: r.position ?? 0,
      })),
    };
  },
});

registerTool({
  id: 'gsc.url_inspection',
  kind: 'read',
  riskTier: 'T0',
  supportsDryRun: false,
  inputSchema: z.object({ siteUrl: z.string(), inspectionUrl: z.string() }),
  outputSchema: z.object({ verdict: z.string(), coverageState: z.string() }),
  async invoke(args) {
    const sc = google.searchconsole({ version: 'v1', auth: auth() });
    const res = await sc.urlInspection.index.inspect({
      requestBody: { siteUrl: args.siteUrl, inspectionUrl: args.inspectionUrl },
    });
    return {
      verdict: res.data.inspectionResult?.indexStatusResult?.verdict ?? 'UNKNOWN',
      coverageState: res.data.inspectionResult?.indexStatusResult?.coverageState ?? 'UNKNOWN',
    };
  },
});
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/tools/llm.ts`

````text
import { z } from 'zod';
import { registerTool } from '../runtime/registry.js';

registerTool({
  id: 'llm.generate',
  kind: 'read',
  riskTier: 'T0',
  supportsDryRun: false,
  inputSchema: z.object({
    system: z.string(),
    prompt: z.string(),
    maxTokens: z.number().default(2000),
    json: z.boolean().default(false),
  }),
  outputSchema: z.object({ text: z.string() }),
  async invoke(args) {
    const key = process.env.GEMINI_API_KEY;
    if (!key) throw new Error('GEMINI_API_KEY not set (free at aistudio.google.com)');
    const res = await fetch(
      `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=${key}`,
      {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify({
          systemInstruction: { parts: [{ text: args.system }] },
          contents: [{ role: 'user', parts: [{ text: args.prompt }] }],
          generationConfig: {
            maxOutputTokens: args.maxTokens,
            ...(args.json ? { responseMimeType: 'application/json' } : {}),
          },
        }),
      },
    );
    if (!res.ok) throw new Error(`Gemini ${res.status}: ${await res.text()}`);
    const json = (await res.json()) as any;
    const text = json.candidates?.[0]?.content?.parts?.[0]?.text ?? '';
    return { text };
  },
});
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/tools/psi.ts`

````text
import { z } from 'zod';
import { registerTool } from '../runtime/registry.js';

registerTool({
  id: 'psi.audit',
  kind: 'read',
  riskTier: 'T0',
  supportsDryRun: false,
  inputSchema: z.object({ url: z.string(), strategy: z.enum(['mobile', 'desktop']).default('mobile') }),
  outputSchema: z.object({
    performance: z.number(),
    lcp: z.number().nullable(),
    inp: z.number().nullable(),
    cls: z.number().nullable(),
    opportunities: z.array(z.object({ id: z.string(), title: z.string(), savingsMs: z.number() })),
  }),
  async invoke(args) {
    const u = new URL('https://www.googleapis.com/pagespeedonline/v5/runPagespeed');
    u.searchParams.set('url', args.url);
    u.searchParams.set('strategy', args.strategy);
    u.searchParams.set('category', 'performance');
    if (process.env.PSI_API_KEY) u.searchParams.set('key', process.env.PSI_API_KEY);

    const res = await fetch(u);
    if (!res.ok) throw new Error(`PageSpeed ${res.status}: ${await res.text()}`);
    const json = (await res.json()) as any;
    const audits = json.lighthouseResult?.audits ?? {};
    const perf = (json.lighthouseResult?.categories?.performance?.score ?? 0) * 100;
    return {
      performance: Math.round(perf),
      lcp: audits['largest-contentful-paint']?.numericValue ?? null,
      inp: audits['interaction-to-next-paint']?.numericValue ?? null,
      cls: audits['cumulative-layout-shift']?.numericValue ?? null,
      opportunities: Object.values(audits)
        .filter((a: any) => a?.details?.type === 'opportunity' && a.numericValue > 0)
        .map((a: any) => ({ id: a.id, title: a.title, savingsMs: Math.round(a.numericValue) })),
    };
  },
});
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/web/app.js`

````javascript
let kind='caption',brands=[],activeContent=null;
const $=id=>document.getElementById(id);const req=async(url,opts={})=>{const r=await fetch(url,{headers:{'content-type':'application/json',...(opts.headers||{})},...opts});const d=await r.json();if(!r.ok)throw new Error(d.error||'Request failed');return d};
function msg(id,s){$(id).textContent=s}
document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{document.querySelectorAll('nav button').forEach(x=>x.classList.remove('active'));document.querySelectorAll('.tab').forEach(x=>x.classList.remove('show'));b.classList.add('active');$(b.dataset.tab).classList.add('show');if(b.dataset.tab==='library')loadItems()});
document.querySelectorAll('#types button').forEach(b=>b.onclick=()=>{document.querySelectorAll('#types button').forEach(x=>x.classList.remove('chosen'));b.classList.add('chosen');kind=b.dataset.kind});
async function init(){try{const h=await req('/api/health');msg('connection',`AI ${h.ai?'ready':'needs key'} · Web ${h.internetResearch?'connected':'needs key'} · Video ${h.video?'ready':'needs provider'}`);brands=await req('/api/brands');$('brand').innerHTML='<option value="">General / no brand</option>'+brands.map(b=>`<option value="${b.id}">${b.name}</option>`).join('');}catch(e){msg('connection',e.message)}}
$('generate').onclick=async()=>{try{msg('busy','Creating…');const d=await req('/api/content',{method:'POST',body:JSON.stringify({kind,prompt:$('prompt').value,brandId:$('brand').value||undefined,options:{title:$('title').value,size:$('size').value,voice:$('voice').value,duration:Number($('duration').value),aspect_ratio:$('ratio').value}})});activeContent=d;$('editTitle').value=d.title;$('editor').value=d.body;let m=JSON.parse(d.metadata||'{}');$('asset').innerHTML=m.file?(d.kind==='audio'?`<audio controls src="${m.file}"></audio>`:`<img style="max-width:100%;max-height:500px" src="${m.file}">`):m.url?`<a target="_blank" href="${m.url}">Open generated image</a>`:m.urls?`<a target="_blank" href="${Array.isArray(m.urls)?m.urls[0]:m.urls}">Open generated video</a> · ${m.status||''}`:d.kind==='video'?`Video job: ${m.status||'processing'} <button class="secondary" id="pollVideo">Check status</button>`:'';if(d.kind==='video'&&m.pollUrl){const poll=$('pollVideo');if(poll)poll.onclick=async()=>{try{const v=await req('/api/video/'+d.id);const url=Array.isArray(v.urls)?v.urls[0]:v.urls;$('asset').innerHTML=url?`<a target="_blank" href="${url}">Open generated video</a> · ${v.status}`:`Video status: ${v.status}`;}catch(e){$('asset').textContent=e.message}}}msg('busy','Saved to library');}catch(e){msg('busy',e.message)}};
$('save').onclick=async()=>{if(!activeContent)return msg('feedbackStatus','Generate or open an asset first.');try{await req('/api/content/'+activeContent.id,{method:'PUT',body:JSON.stringify({title:$('editTitle').value,body:$('editor').value})});msg('feedbackStatus','Edits saved.');}catch(e){msg('feedbackStatus',e.message)}};
async function rate(rating){if(!activeContent||!$('brand').value)return msg('feedbackStatus','Select a brand and generate content first.');const feedback=prompt('What should the AI keep doing or change?')||'';try{await req('/api/content/'+activeContent.id+'/feedback',{method:'POST',body:JSON.stringify({brandId:$('brand').value,rating,feedback})});msg('feedbackStatus','Feedback saved to brand learning memory.');}catch(e){msg('feedbackStatus',e.message)}}$('good').onclick=()=>rate(5);$('bad').onclick=()=>rate(1);
$('saveBrand').onclick=async()=>{try{const b=await req('/api/brands',{method:'POST',body:JSON.stringify({name:$('bname').value,website:$('bwebsite').value,voice:$('bvoice').value,audience:$('baudience').value,products:$('bproducts').value,pillars:$('bpillars').value,rules:$('brules').value})});msg('brandStatus','Brand profile saved.');await init();$('brand').value=b.id;}catch(e){msg('brandStatus',e.message)}};
$('researchBtn').onclick=async()=>{try{$('researchResult').textContent='Searching the live web and analysing sources…';const d=await req('/api/research',{method:'POST',body:JSON.stringify({query:$('researchQuery').value,brandId:$('brand').value||undefined})});$('researchResult').textContent=d.brief+'\n\nSOURCES\n'+d.results.map(x=>`${x.title}
${x.url}
${x.description}`).join('\n\n');}catch(e){$('researchResult').textContent=e.message}};
async function loadItems(){try{const xs=await req('/api/content');$('items').innerHTML=xs.map(x=>`<div class="item"><div><b>${x.title}</b><small>${x.kind} · ${x.created_at} · ${x.status}</small></div><button class="secondary" data-id="${x.id}">Open</button></div>`).join('')||'No saved content yet.';document.querySelectorAll('#items button').forEach(b=>b.onclick=async()=>{const x=xs.find(v=>v.id===b.dataset.id);activeContent=x;$('editTitle').value=x.title;$('editor').value=x.body;document.querySelector('[data-tab="studio"]').click()});}catch(e){$('items').textContent=e.message}}$('refresh').onclick=loadItems;init();
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/web/index.html`

````html
<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Biko AI Marketing Studio</title><link rel="stylesheet" href="/style.css"></head><body><aside><div class="brand">BIKO<span>AI</span></div><small>AUTONOMOUS MARKETING</small><nav><button class="active" data-tab="studio">✦ Content Studio</button><button data-tab="research">◎ Live Research</button><button data-tab="brands">▦ Brand Memory</button><button data-tab="library">▤ Content Library</button></nav><div class="foot">Connected workspace<br><b id="connection">Checking services…</b></div></aside><main><header><div><small>BIKO MARKET / WORKSPACE</small><h1>AI Marketing Studio</h1><p>Research, create, edit and improve every part of your marketing.</p></div><div class="pill">● AI WORKSPACE</div></header>
<section id="studio" class="tab show"><div class="grid"><div class="panel wide"><h2>What are we creating?</h2><div class="types" id="types"><button class="chosen" data-kind="caption">Caption</button><button data-kind="copy">Write-on</button><button data-kind="script">Video script</button><button data-kind="blog">Blog</button><button data-kind="strategy">Strategy</button><button data-kind="calendar">Content plan</button><button data-kind="image">Image</button><button data-kind="audio">Audio / voiceover</button><button data-kind="video">Video</button></div><label>Brand</label><select id="brand"><option value="">General / no brand</option></select><label>Creative brief</label><textarea id="prompt" rows="5" placeholder="Describe the audience, objective, offer, platform, tone, visual direction, length…"></textarea><div class="row"><button class="primary" id="generate">Generate content ↗</button><span id="busy"></span></div><p class="hint">AI text, image and audio use OpenAI credentials. Video uses the configured Replicate model. Internet research uses Brave Search.</p></div><div class="panel"><h2>Creative controls</h2><label>Output title</label><input id="title" placeholder="Campaign / asset name"><label>Image size</label><select id="size"><option>1024x1024</option><option>1024x1536</option><option>1536x1024</option></select><label>Voice</label><select id="voice"><option>alloy</option><option>ash</option><option>coral</option><option>echo</option><option>fable</option><option>onyx</option><option>nova</option><option>shimmer</option></select><label>Video duration</label><select id="duration"><option>5</option><option>8</option><option>10</option></select><label>Aspect ratio</label><select id="ratio"><option>9:16</option><option>16:9</option><option>1:1</option></select></div></div><div class="panel editor"><div class="row between"><div><h2>Editor</h2><small>Editable draft • changes save to your content library</small></div><button id="save" class="secondary">Save edits</button></div><input id="editTitle" placeholder="Asset title"><textarea id="editor" rows="14" placeholder="Your generated content will appear here. You can edit it directly…"></textarea><div id="asset"></div><div class="row"><button class="secondary" id="good">👍 Useful</button><button class="secondary" id="bad">👎 Needs improvement</button><span id="feedbackStatus"></span></div></div></section>
<section id="research" class="tab"><div class="panel"><h2>Live Internet Research</h2><p>Search current web sources, then ask the built-in AI to turn the evidence into a cited brief.</p><textarea id="researchQuery" rows="3" placeholder="Research competitors, trends, keywords, audience questions, market changes…"></textarea><button class="primary" id="researchBtn">Search the web + analyse</button><div id="researchResult"></div></div></section>
<section id="brands" class="tab"><div class="panel"><h2>Brand profile & learning memory</h2><p>Save brand voice, audience, products, content pillars and restrictions. Feedback is remembered and used in future generations for that brand.</p><div class="grid"><div><label>Brand name</label><input id="bname" placeholder="Brand name"><label>Website</label><input id="bwebsite" placeholder="https://"><label>Voice and tone</label><textarea id="bvoice" rows="3" placeholder="Bold, premium, friendly…"></textarea></div><div><label>Audience</label><textarea id="baudience" rows="3"></textarea><label>Products / services</label><textarea id="bproducts" rows="3"></textarea><label>Content pillars</label><textarea id="bpillars" rows="3"></textarea><label>Rules / claims to avoid</label><textarea id="brules" rows="2"></textarea></div></div><button class="primary" id="saveBrand">Save brand memory</button><span id="brandStatus"></span></div></section>
<section id="library" class="tab"><div class="panel"><div class="row between"><h2>Content library</h2><button class="secondary" id="refresh">Refresh</button></div><div id="items"></div></div></section></main><script src="/app.js"></script></body></html>
````

---

## File: `biko-autonomous-marketing-agent/gateway/src/web/style.css`

````css
:root{font-family:Inter,ui-sans-serif,system-ui;color:#17211d;background:#f4f6f4}*{box-sizing:border-box}body{margin:0;display:flex}aside{width:245px;background:#10251e;color:#fff;min-height:100vh;padding:30px 18px;position:fixed} .brand{font-size:26px;font-weight:900;letter-spacing:-1px}.brand span{color:#b7e46c}aside small{color:#a5b7ae;font-size:10px;letter-spacing:2px}nav{display:grid;gap:9px;margin-top:50px}nav button{background:transparent;color:#c8d4ce;text-align:left;border:0;padding:14px;border-radius:9px;cursor:pointer}nav button.active,nav button:hover{background:#244236;color:white}.foot{position:absolute;bottom:28px;color:#a5b7ae;font-size:12px;line-height:2}main{margin-left:245px;width:calc(100% - 245px);padding:36px 4vw;max-width:1600px}header{display:flex;justify-content:space-between;align-items:center;margin-bottom:28px}header small{letter-spacing:1.5px;color:#75837b;font-weight:700}h1{font-size:34px;margin:7px 0}h2{margin:0 0 16px;font-size:19px}p{color:#64736b;line-height:1.6}.pill{background:#e4f1dd;color:#32612b;border-radius:20px;padding:9px 14px;font-size:12px;font-weight:700}.grid{display:grid;grid-template-columns:1.6fr 1fr;gap:16px}.panel{background:white;border:1px solid #e2e9e3;border-radius:15px;padding:23px;margin-bottom:16px;box-shadow:0 5px 20px #17352308}.wide{grid-column:span 1}.types{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 22px}.types button,.secondary{background:#f2f5f2;border:1px solid #dce5dd;color:#31483a;padding:9px 13px;border-radius:8px;cursor:pointer}.types .chosen{background:#173c2b;color:#fff;border-color:#173c2b}label{display:block;font-size:12px;font-weight:700;color:#526158;margin:14px 0 6px}input,textarea,select{width:100%;padding:12px;border:1px solid #dce4dd;border-radius:8px;font:inherit;color:#203128;background:#fff}textarea{resize:vertical;line-height:1.55}.primary{background:#1d583b;color:white;border:0;border-radius:8px;padding:12px 18px;font-weight:700;cursor:pointer}.secondary{font-weight:600}.row{display:flex;gap:10px;align-items:center;margin-top:14px}.between{justify-content:space-between}.hint,small{font-size:12px;color:#819087}.editor{margin-top:0}.editor textarea{margin-top:12px;font-family:ui-monospace,monospace}.tab{display:none}.tab.show{display:block}.item{border-top:1px solid #edf0ed;padding:15px 0;display:flex;justify-content:space-between;gap:15px}.item b{display:block}.item small{display:block;margin-top:5px}#researchResult{margin-top:20px;white-space:pre-wrap;line-height:1.6}#asset a{color:#1d583b}.status{font-size:12px;color:#52745c}@media(max-width:850px){aside{width:68px;padding:18px 8px}aside .brand{font-size:0}aside .brand:first-letter{font-size:24px}aside small,nav button{font-size:0}nav button{height:48px}nav button:after{content:'•';font-size:20px}main{margin-left:68px;width:calc(100% - 68px);padding:20px 14px}.grid{grid-template-columns:1fr}.wide{grid-column:auto}header{align-items:flex-start;gap:10px}h1{font-size:26px}}
````

---

## File: `biko-autonomous-marketing-agent/gateway/tsconfig.json`

````json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "outDir": "dist",
    "types": [
      "node"
    ]
  },
  "include": [
    "src/**/*.ts"
  ]
}
````

---
