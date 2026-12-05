# Biko Marketing OS: Master Specification (everything from this chat)

This single file contains every document produced or supplied in this conversation, in the order it was created, plus a log of every decision, output and open question. Nothing is summarised away. Where a source is too large or is code rather than a document, the file contains its full manifest with checksums instead; the complete source is in the project archive.

**Status of everything in this file: specification and records. No feature is built or tested, except the syntax checks listed in Part 2.**

---

## How to read this file

| Part | Content | Status |
|---|---|---|
| 0 | This front matter: decision log, open items, provenance | Record |
| 1 | Conversation log: every turn, its output, what was verified | Record |
| 2 | Verification record: exact checks run, exact results, checks not run | Record |
| 3 | Decision register, including how decision D1 is settled | Decision |
| 4 | Master Build Prompt (verbatim, as supplied) | Source |
| 5 | Biko Markets OS Final Handoff, v1.0 (verbatim, as supplied) | Source |
| 6 | Biko Markets OS Final Handoff, v1.1 (corrected) | Source |
| 7 | Biko Markets OS scaffold, first attempt (superseded; not built on your code) | Superseded |
| 8 | Phase 0 audit of your project | Record |
| 9 | Complete specification (design, not built) | Specification |
| 10 | Your project's configuration and documentation files (verbatim) | Source |
| 11 | Project source manifest (file list and SHA-256; code not embedded) | Manifest |

---

## 0. Decision register

| # | Decision | Status | Resolution |
|---|---|---|---|
| D1 | Which backend is the system of record (Python/SQLite or Node/Supabase) | **Settled by evidence rule** | Chosen by a Phase 0 benchmark, not by preference. Both stacks run the same five checks (§3.2). The stack that passes more checks becomes the system of record. A tie goes to Python, because it has the test suite and the worker container. This rule was accepted in conversation ("it will choose itself"). |
| D2 | Database | Open | Follows D1. SQLite with FTS5 if Python wins. |
| D3 | Remove third-party beacon and session recorder from `index.html` | **Open** | Recommended: remove. Not changed without your confirmation. |
| D4 | 138-task taxonomy | **Open** | File not in the project archive. Phase 1 loads it when supplied. |
| D5 | Telegram runtime and file size limit | Open | Long polling; cloud Bot API caps downloads at 20 MB. |
| D6 | Model providers | Open | Mock for tests; Ollama, Gemini, Groq, OpenRouter optional. |
| D7 | Publishing | Open | Off by default; requires approval and disengaged kill switch. |

## 1. Open items (as of this file)

1. Run the Phase 0 baseline on a machine with network access (`npm ci`, `pip install -r backend/requirements.txt`, `pytest`, `tsc -b`, `vite build`, `eslint`). The sandbox cannot reach package registries.
2. Supply the 138-task taxonomy file, if it exists.
3. Confirm D3 (remove the beacon and recorder).
4. Supply Telegram bot token (as an environment variable, never in chat) and a test chat ID for Phase 2.
5. Supply Brand Bible files, one per brand, for Phase 3.

---

## 0.1 Provenance rules used to assemble this file

- Sources are copied byte for byte. They are not reformatted, corrected or shortened.
- Source files were located by the names used in this chat.
- Each source's SHA-256 is listed in Part 11 so the copy can be checked against the original.
- The project archive's internal folder name is `agon-agent_2-bfdef05c`. The product name in the code and documents is "Biko" / "Self-Evolving Marketing OS". Both names refer to the same project; this was not verified beyond the file contents.

---

# Part 1. Conversation log

Each entry lists the request, what was produced, and what was verified. "Verified" means a command was run and its result is shown.

### Turn 1: Biko Markets OS handoff review
- **Request:** Review the pasted v1.0 handoff and produce a final handoff file.
- **Produced:** v1.1 handoff (Part 6).
- **Corrections made:**
  1. Category H task counts reconciled so each row sums to its total (89 total, 59 in-OS, 21 integrated, 9 human-only).
  2. Bot write boundaries made consistent with the stated design.
  3. `ApprovalDecision` made a discriminated union: reason required for reject, optional for approve.
  4. T3 approval wording unified (mandatory approval, 2FA, two-step confirm).
  5. PageSpeed removed from the integrated-tools list it was not in.
  6. Closing offer replaced with a concrete first action.
- **Verified:** Counts recomputed by hand in the review. No tool run.

### Turn 2: Build the handoff's Phase 0 and Phase 1
- **Request:** Build everything in the pasted text.
- **Produced:** A new project in `/home/claude/Biko_Markets_OS/` (32 files), packaged as a `.tar.gz`. Contents: zod contracts, RBAC matrix, gateway fetch wrapper, TanStack Query hooks, WebShell and TelegramShell, 23 routes, MSW fixtures, notification templates, grammY bot with `/start`, `/pulse`, `/approvals`, `/help`, approve/reject/snooze callbacks.
- **Verified:** Relative imports checked by script (none unresolved). **Not verified:** TypeScript compile, lint, build, bot run. No dependencies installed.
- **Later admission:** This was a new project that ignored your existing code, which your brief rules out. Superseded by Turn 5. Source in Part 7.

### Turn 3: One file
- **Request:** Put the full scaffold in one file.
- **Produced:** `Biko_Markets_OS_Full.md` (1,696 lines, 32 files, each under its path heading). Included in Part 7.
- **Verified:** Line count and heading count (32) checked.

### Turn 4: Master Build Prompt and project configuration
- **Request:** Full build of "Biko Expert Marketing OS" based on the attached master prompt and config files.
- **Produced:** No code. The request was blocked: the attachments were configuration and documentation only, with no `src/`, `api/` or `backend/`. A GitHub lookup failed (GitHub not linked to the chat). I listed what was needed and the phase plan.
- **Verified:** Attachment folder listed, and the upload manifest checked. No source code present.

### Turn 5: Full project zip
- **Request:** The full project (uploaded as a zip, not on GitHub).
- **Produced:**
  - Extracted to `/home/claude/biko_repo/agon-agent_2-bfdef05c/` (198 files; 55 in `api/`, 76 Python files across `backend/app/` and `backend/tests/`, 424 pytest test functions, React pages in `src/`).
  - Phase 0 audit, `docs/PHASE0_AUDIT.md` (Part 8).
- **Findings (all traced in code):**
  - Telegram documents are saved as a row containing only the file name and caption. The file is never downloaded or read (Node `api/telegram-webhook.js`, lines 517–525). The Python bot has no document handling.
  - Whisper transcription, FFmpeg assembly, Piper voiceover, OCR and office-document extraction appear only as text. No import or call exists.
  - No "Today's Work" navigation item. The calendar's "Today" button only changes the view.
  - No 138-task taxonomy in the archive.
  - Two parallel stacks (Node/Supabase and Python/SQLite) with duplicated Telegram bots, content generators and schedulers.
  - Third-party page-view beacon and session recorder in `index.html`.
- **Verified:**
  - `node --check` on all 55 `api/*.js` files: 55 passed.
  - `python3 -m py_compile` on all 76 Python files in `backend/app` and `backend/tests`: 76 passed.
  - Polling confirmed in `telegram_bot.py` (`getUpdates`); no `getFile` or document handling in it.
- **Not verified (failed to run):**
  - `npm ci`: npm registry does not resolve from the sandbox.
  - `pip install`: PyPI does not resolve.
  - `pytest`, `tsc -b`, `vite build`, `eslint`: depend on the installs.
  - Live Telegram API: `api.telegram.org` refused by sandbox egress policy (HTTP 403 on CONNECT).

### Turn 6: Complete specification
- **Request:** Full spec for the whole master brief.
- **Produced:** `docs/BIKO_COMPLETE_SPEC.md` (848 lines, 27 sections). Included in Part 9.
- **Verified:** All internal section references checked against headings; one heading corrected.
- **Not verified:** Everything in the spec. It is a design.

### Turn 7: Everything in one file
- **Request:** All of this chat in one full spec file, nothing left out. Stated decision: "It will choose itself" (applied to D1).
- **Produced:** This file.
- **Decision recorded:** D1 is settled by the evidence rule in §3.2.

---

# Part 2. Verification record

### 2.1 Checks run, with results

| Check | Command (summary) | Result |
|---|---|---|
| Node syntax | `node --check api/*.js` | 55 of 55 passed |
| Python syntax | `python3 -m py_compile` on `backend/app` and `backend/tests` | 76 of 76 passed |
| Scaffold imports (Turn 2) | Script resolving relative imports | 0 unresolved |
| Telegram polling | Search for `getUpdates` in `telegram_bot.py` | Found (line 461) |
| Telegram document handling (Python) | Search for `getFile` and `document` | None found |
| Telegram document handling (Node) | Read `telegram-webhook.js` lines 500–560 | Stores file name and caption only |
| Extraction libraries | Search requirements and code | None present |
| Whisper, FFmpeg, Piper imports | Search for imports and subprocess calls | None present |
| 138-task library | Search for "138", "taxonomy", "task_id" | None present |
| Today's Work route | Search `src/` for "Today" | Calendar button only |

### 2.2 Checks not run

| Check | Reason |
|---|---|
| `npm ci` | npm registry not resolvable from sandbox |
| `pip install -r backend/requirements.txt` | PyPI not resolvable from sandbox |
| `pytest` (424 functions) | Requires installed dependencies |
| `tsc -b`, `vite build`, `eslint` | Requires installed dependencies |
| Playwright tests | None written |
| Live Telegram calls | Telegram API blocked by sandbox policy |
| Any acceptance criterion (22) | None run |

**No test in this project has been reported as passing.**

---

# Part 3. Decision register detail

### 3.1 Why D1 is settled by evidence
Your statement was that the system of record "will choose itself." This file implements that as a measurable rule, so the choice does not depend on preference or on the author.

### 3.2 The five benchmark checks
Each stack is run against the same five checks on a networked machine. A check passes only with command output attached.

| # | Check | Python stack pass condition | Node stack pass condition |
|---|---|---|---|
| B1 | Install and start | `pip install -r requirements.txt` succeeds and the app serves `/healthz` | `npm ci` succeeds and `vercel dev` (or the equivalent local server) serves the dashboard |
| B2 | Automated tests | `pytest` runs, and the pass count is reported | Test suite exists and runs. Currently none, so this check fails by default. |
| B3 | Telegram document path | A document update reaches the handler and produces stored extracted text | Same test |
| B4 | Daily task generation | Generation endpoint exists and is idempotent | Same test |
| B5 | Brand isolation | Two brands never share retrieved context (test) | Same test |

### 3.3 Result rule
- The stack with more passing checks becomes the system of record.
- A tie goes to Python.
- Until B1–B5 are run, D1 remains provisional, and Phase 1 does not start.

### 3.4 Current expectation (from the code, not from a run)
Node currently fails B2 by default (no test suite), and fails B3 as documented in Part 8. Python has a test suite and no document path, so it fails B3 today too. The expected result is therefore Python, but this is a prediction from reading the code, and only the benchmark settles it.

---

# Part 4. Master Build Prompt (verbatim)

The text below is the complete attachment supplied in this conversation.

```
### `895be3a1-attachment.txt`

````text
MASTER BUILD PROMPT — BIKO EXPERT MARKETING OS

Full implementation, integration, automation and operational deployment

You are acting as a principal software architect, senior full-stack engineer, AI systems engineer, digital marketing director, SEO strategist and automation specialist.

Your assignment is to turn my existing Biko project into a complete, working, integrated AI-powered Digital Marketing Operating System.

This is a software implementation assignment, not a brainstorming exercise.

I do not want:

- A mockup or demonstration.
- A static dashboard with non-functional buttons.
- Sample data pretending to be live data.
- A collection of disconnected scripts.
- Pseudocode or placeholder functions.
- A new project that ignores my existing source code.
- A ZIP containing incomplete files.
- A system that merely recommends work without actually executing the work it can legitimately perform.

I want a functioning marketing operations platform that coordinates specialist agents, reads source materials, understands different brands, plans work, produces complete marketing deliverables, connects to external services and executes approved tasks.

---

PART 1 — FIRST UNDERSTAND THE EXISTING PROJECT

Before changing anything:

1. Inspect the entire existing repository and its folder structure.
2. Read every relevant README, specification, architecture document, configuration file, database schema, existing skill, tool registry and execution engine.
3. Identify the existing technologies, working features, broken features, missing integrations and duplicated modules.
4. Trace how the current Telegram bot receives messages and handles commands.
5. Identify why the existing system does not properly read content sent through Telegram.
6. Identify the existing daily work/task interface and why pressing its button does not take the user directly into the actual work.
7. Check the current AI model integration and confirm how prompts, outputs, errors and memory are handled.
8. Preserve working functionality. Do not overwrite working modules unnecessarily.

Create a clear implementation plan based on the actual codebase, then proceed with implementation.

Do not stop after producing the plan.

PART 2 — THE CORE PRODUCT

Build Biko as one integrated marketing operating system.

The platform should have these connected layers:

1. Marketing Intelligence.
2. Brand Intelligence and Memory.
3. Specialist AI Agents.
4. Marketing Task Management.
5. Daily Work Desk.
6. Content Production Studio.
7. SEO and GEO Intelligence.
8. Campaign Management.
9. Social Media Management.
10. Paid Advertising Operations.
11. CRM and Lead Management.
12. Analytics and Reporting.
13. Workflow Automation.
14. External Integrations.
15. Approval and Execution Engine.

All modules must share a common database, brand context, task records, permissions and audit history.

The system must coordinate work instead of operating as unrelated tools.

PART 3 — THE EXPERT DIGITAL MARKETER TASK LIBRARY

Create a comprehensive, structured marketing task taxonomy covering at least these 12 disciplines:

1. Marketing strategy and business planning.
2. Audience and market research.
3. Brand strategy and positioning.
4. SEO, local SEO and Generative Engine Optimization.
5. Content marketing and editorial.
6. Social media and community management.
7. Paid advertising and performance marketing.
8. Email marketing, CRM and lifecycle marketing.
9. Website management, CRO and ecommerce.
10. Analytics, measurement and experimentation.
11. Creative production and asset management.
12. Marketing operations, partnerships and sales enablement.

Use the existing 138-task taxonomy as the initial baseline where it exists. Expand it where necessary, remove duplication and ensure every task is operationally defined.

Each task must have:

- Unique task ID.
- Discipline.
- Task name.
- Detailed description.
- Expected result.
- Required inputs.
- Required tools.
- Assigned specialist agent.
- Dependencies.
- Execution algorithm.
- Frequency or trigger.
- Priority.
- Risk classification.
- Approval requirements.
- Output format.
- Quality-control criteria.
- Completion conditions.

Do not create meaningless tasks just to increase the number.

PART 4 — THE DAILY WORK DESK

This is one of the most important parts of the system.

When I open Biko and press Today's Work, it must take me directly into the actual work for that day.

It must not simply open a list of tasks or a decorative dashboard.

Implement the following:

Daily task generation

The system should automatically determine what needs to be done based on:

- Daily responsibilities.
- Weekly responsibilities.
- Monthly responsibilities.
- Active campaigns.
- Brand-specific priorities.
- Upcoming deadlines.
- Outstanding tasks.
- Performance problems.
- New content received.
- Research opportunities.
- Scheduled reporting.
- Pending approvals.

Daily work interface

Every task should display:

- Task name.
- Brand/client.
- Assigned agent.
- Objective.
- Priority.
- Deadline.
- Status.
- Required inputs.
- Dependencies.
- Expected deliverable.
- Execution button.

When I press a task

Open that exact task's working interface.

The interface should contain:

1. Task brief.
2. Brand context.
3. Relevant source material.
4. Research and evidence.
5. Assigned agent.
6. Execution instructions.
7. Live progress.
8. Generated deliverables.
9. Quality checks.
10. Approval controls.
11. Execution history.

The task must actually run when I press Execute.

Task lifecycle

Implement a persistent task state machine:

Queued → Ready → Running → Draft Ready → Awaiting Approval → Executing → Verifying → Completed.

Also support:

- Blocked.
- Failed.
- Rejected.
- Cancelled.
- Retry.

Do not mark a task complete just because an AI response was generated.

Completion must be based on the task's actual acceptance criteria.

Work coordination algorithm

Implement a central orchestration engine that:

1. Identifies the task.
2. Loads the correct brand.
3. Checks dependencies.
4. Retrieves relevant information.
5. Selects the correct specialist.
6. Determines the required tools.
7. Executes the task.
8. Validates the output.
9. Requests approval where necessary.
10. Executes approved external actions.
11. Verifies the result.
12. Saves the deliverable and updates the task.

The engine must support retries, timeouts, error handling, idempotency and audit logs.

PART 5 — TELEGRAM CONTENT INTELLIGENCE

This feature must be implemented properly.

I want to send content directly to my Telegram bot.

Examples:

- PDF documents.
- Word documents.
- PowerPoint presentations.
- Excel files.
- Images.
- Screenshots.
- Text.
- URLs.
- Audio.
- Video.
- Marketing references.
- Competitor advertisements.
- Articles.
- Brand guidelines.
- Campaign briefs.

The system must actually read and process the content.

Required workflow

Step 1: Receive

Receive the Telegram message or attachment.

Step 2: Extract

Download the attachment and extract its readable content.

Use appropriate libraries for each format.

For images, implement OCR and, where available, image understanding.

For audio and video, implement speech transcription and clearly distinguish transcription from visual analysis.

For URLs, retrieve accessible page content safely.

For unsupported or unreadable content, explain the exact problem. Never pretend that the content was read.

Step 3: Understand

Analyse the source material and identify:

- Main subject.
- Important information.
- Marketing objective.
- Target audience.
- Products and services.
- Offers.
- Facts and claims.
- Important dates.
- Brand references.
- Content opportunities.
- Relevant marketing channels.

Step 4: Ask for the brand

After successfully reading the content, Biko must ask:

"Which brand should I apply this content to?"

Present the user's registered brands where possible.

Allow the user to select a brand or add a new one.

Step 5: Apply brand intelligence

Retrieve the selected brand's Brand Bible.

Use its:

- Positioning.
- Audience.
- Products and services.
- Tone of voice.
- Messaging pillars.
- Visual identity.
- Colours.
- Typography.
- Logo rules.
- Preferred CTAs.
- Hashtags.
- SEO keywords.
- Brand restrictions.
- Verified facts.

Never mix the information of two different brands.

If brand information is missing, ask for it or mark assumptions clearly.

Step 6: Create complete content

Do not merely summarise the source or suggest ideas.

Create actual, ready-to-use marketing materials.

The output should include, where relevant:

1. Source analysis.
2. Marketing strategy.
3. Campaign angle.
4. Target audience.
5. Content objective.
6. Main message.
7. Complete social media captions.
8. Multiple hook options.
9. Instagram carousel with exact copy for every slide.
10. Facebook adaptation.
11. LinkedIn adaptation.
12. TikTok adaptation.
13. X adaptation.
14. Short-form video scripts.
15. Scene-by-scene video direction.
16. Voiceover.
17. On-screen text.
18. Image-generation prompts.
19. Graphic design direction.
20. SEO titles and descriptions.
21. Relevant keywords.
22. Hashtag suggestions.
23. CTA.
24. Publishing checklist.
25. Repurposing opportunities.

Only include relevant channels and deliverables for the selected brand and objective.

The final output must be comprehensive and professionally written.

Deliver long outputs as downloadable documents rather than truncating Telegram messages.

Save the source, extracted text, selected brand, generated content and status in the system.

PART 6 — BRAND INTELLIGENCE

Build a multi-brand management system.

Each brand must have an independent profile.

The system should support:

- Multiple clients.
- Multiple brands per account.
- Brand onboarding.
- Brand Bible uploads.
- Brand memory.
- Product and service catalogues.
- Audience profiles.
- Brand positioning.
- Competitor lists.
- Content pillars.
- Approved messaging.
- Visual identity.
- Brand restrictions.
- Previous campaigns.
- Content history.
- Performance history.

The AI must retrieve the correct brand information automatically whenever it works on a task.

Create brand-specific memory retrieval rather than using one global prompt for every client.

PART 7 — SEO AND GEO INTELLIGENCE ENGINE

Use the SEO reference image I supplied as a conceptual architectural requirement.

Build a proper keyword-to-site architecture engine.

A. Keyword discovery

Discover and organise keywords, including:

- How-to.
- Near me.
- Cost.
- Pricing.
- Compare.
- Versus.
- Best.
- Top.
- Alternatives.
- Reviews.
- Transactional.
- Informational.
- Local.
- Navigational.

Store keyword source, date, country, language, metrics and confidence.

Do not fabricate search volume or keyword difficulty.

B. Search intent classification

Classify queries by actual user intent.

C. Keyword clustering

Group keywords according to shared search intent and user needs.

Avoid creating several pages targeting the same intent unnecessarily.

D. Page architecture

Recommend one primary page per coherent intent group.

Support:

- Guides.
- Location pages.
- Pricing pages.
- Comparison pages.
- Best-of lists.
- Product pages.
- Service pages.
- Category pages.
- Landing pages.

E. Internal linking

Build an internal linking graph.

Identify:

- Hub pages.
- Supporting pages.
- Orphan pages.
- Relevant linking opportunities.
- Weak internal link structures.
- Broken internal links.
- Descriptive anchor text opportunities.

F. Site architecture

Build a coherent structure:

Home → Hub → Supporting pages.

Show how each page contributes to the site's topical authority and customer journey.

G. SEO execution

Where connected and authorised, support:

- Technical SEO audits.
- Metadata optimisation.
- Content briefs.
- Content creation.
- Internal-link recommendations.
- Sitemap checks.
- Indexation checks.
- Structured data validation.
- Page performance monitoring.
- Search Console analysis.
- Content refreshes.

H. GEO

Add optimisation for discovery in AI-powered search and answer systems.

Prioritise useful, well-structured, authoritative, accurate and clearly attributable information.

Do not promise rankings or AI citations.

PART 8 — THE TEN COMPETITOR INTELLIGENCE TOOLS

Implement a modular research layer for:

1. Meta Ads Library.
2. Google Ads Transparency Center.
3. Wayback Machine.
4. Competitor website analysis.
5. Competitor SEO analysis.
6. Competitor keyword research.
7. Competitor content monitoring.
8. Competitor social media monitoring.
9. Backlink and referring-domain research.
10. Industry and market trend monitoring.

Use official APIs, public sources and permitted access methods where available.

Use Playwright only where permitted and technically appropriate.

Do not bypass logins, CAPTCHAs, paywalls or access controls.

Every research result must preserve:

- Source URL.
- Retrieval date.
- Competitor.
- Relevant content.
- Evidence.
- Confidence.
- Research limitations.

Do not return fabricated sample results.

PART 9 — FIVE CORE CLIENT DELIVERABLES

The system must reliably produce these five outputs.

1. Campaign briefs

Include:

- Business objective.
- Campaign objective.
- Target audience.
- Market insight.
- Positioning.
- Offer.
- Message pillars.
- Channels.
- Creative concepts.
- Deliverables.
- Budget assumptions.
- Timeline.
- KPIs.
- Risks.

2. Ad and email copy

Generate platform-specific copy, variations, headlines, descriptions, subject lines, complete email bodies, CTAs and testing recommendations.

3. Campaign reporting

Connect to real data sources.

Produce executive summaries, KPI tables, trends, wins, losses, anomalies and actionable next steps.

Never invent metrics.

4. Content calendars

Generate 30-day and 90-day calendars.

Each entry should include:

- Date.
- Brand.
- Platform.
- Content pillar.
- Topic.
- Objective.
- Format.
- Caption.
- Creative direction.
- CTA.
- Status.
- Assigned owner.
- Approval status.

5. Audience research

Produce evidence-based audience segments and personas, including motivations, needs, objections, buying triggers and preferred channels.

Distinguish sourced facts from hypotheses.

PART 10 — SPECIALIST AI AGENTS

Build specialist agents for:

- Marketing Director.
- Marketing Strategist.
- Market Research Analyst.
- Brand Strategist.
- SEO Specialist.
- GEO Specialist.
- Content Strategist.
- Copywriter.
- Social Media Manager.
- Community Manager.
- Creative Director.
- Graphic Design Assistant.
- Video Scriptwriter.
- Performance Marketing Specialist.
- Google Ads Specialist.
- Meta Ads Specialist.
- Email Marketing Specialist.
- CRM Specialist.
- CRO Specialist.
- Web Analyst.
- Marketing Data Analyst.
- Marketing Operations Manager.

Each agent needs:

- Role definition.
- Scope.
- System prompt.
- Required context.
- Tools.
- Input validation.
- Output schema.
- Quality checks.
- Escalation rules.

These agents must coordinate through the central execution engine.

Do not simply create separate chatbots with no shared work state.

PART 11 — CONNECTED NETWORKS AND INTEGRATIONS

Design the integration architecture so the agents can work together.

Potential integrations include:

- Telegram.
- Google Search Console.
- Google Analytics 4.
- PageSpeed Insights.
- Google Ads.
- Meta Ads.
- WordPress.
- LinkedIn.
- Instagram.
- Facebook.
- TikTok.
- YouTube.
- Email providers.
- CRM platforms.
- Scheduling tools.
- GitHub.
- Research providers.
- File storage.
- AI model providers.

Use official APIs wherever possible.

Implement a connector registry with:

- Connection status.
- Credential validation.
- Permissions.
- Health checks.
- Rate limits.
- Error handling.
- Retries.
- Logs.
- Last successful sync.
- Supported actions.

The system must clearly show whether a connector is connected or unavailable.

Do not claim that a service is integrated merely because a connector file exists.

PART 12 — AUTOMATION AND EXECUTION GOVERNANCE

Implement:

- Central task queue.
- Background workers.
- Scheduled jobs.
- Event-driven workflows.
- Agent handoffs.
- Shared task state.
- Persistent memory.
- Database-backed execution history.
- Retry policies.
- Idempotency.
- Error notifications.
- Approval workflows.
- Rollback where technically possible.
- Kill switch.
- Dry-run mode.
- Budget limits.
- Audit logs.

Risk tiers:

T0 — Read-only research and retrieval.

T1 — Internal analysis and drafting.

T2 — External drafts and actions requiring approval.

T3 — Publishing, budget changes, customer communications and consequential external mutations.

T4 — High-risk or irreversible operations, disabled by default.

Never publish, spend money, send bulk messages or modify production websites without the required authorisation.

PART 13 — USER INTERFACE

Create a professional, sophisticated, dark-mode marketing operations interface.

Design direction:

- Bloomberg Terminal meets modern SaaS.
- Near-black background.
- High-contrast typography.
- Blue primary actions.
- Green success indicators.
- Amber approval indicators.
- Red risk indicators.
- Clean data tables.
- Clear status indicators.
- Responsive desktop and mobile layout.

Main navigation:

1. Overview.
2. Today's Work.
3. Task Library.
4. AI Agents.
5. Brands.
6. Content Studio.
7. Content Calendar.
8. SEO Intelligence.
9. Competitor Intelligence.
10. Campaigns.
11. Paid Media.
12. Social Media.
13. CRM and Leads.
14. Analytics.
15. Reports.
16. Integrations.
17. Approvals.
18. Automation.
19. Settings.

Every navigation item and action must work.

Today's Work must be prominent.

When selected, open the actual daily work desk, not a generic dashboard.

PART 14 — TECHNICAL IMPLEMENTATION

Inspect the existing architecture before selecting changes.

Preserve compatible existing code.

Use strict TypeScript or the existing language conventions.

Validate inputs and outputs.

Use database migrations.

Use secure secret management.

Implement structured logging.

Use background workers for long-running jobs.

Use a provider abstraction layer so AI models and external services can be changed without rewriting the entire platform.

Do not hardcode API keys.

Do not silently swallow errors.

Do not leave TODOs in core workflows.

Do not replace actual integrations with simulated responses.

PART 15 — TESTING AND ACCEPTANCE CRITERIA

You must test the actual implementation.

At minimum, verify:

1. The application starts.
2. The database migrations run.
3. The daily task board loads.
4. Daily task generation is idempotent.
5. The Today's Work button opens the correct date's work.
6. A task can be opened and executed.
7. A generated output is persisted.
8. Failed execution is not marked completed.
9. Telegram receives a document.
10. Telegram downloads and extracts the document.
11. Biko asks which brand to apply it to.
12. The selected brand's profile is retrieved.
13. Brand-specific content is generated.
14. Full carousel copy is produced.
15. Full video scripts are produced.
16. Long content is delivered as a document.
17. The 138-task library loads correctly.
18. SEO keyword clustering works.
19. The page architecture and internal-link graph can be generated.
20. Connector health checks accurately report connection status.
21. Approval controls prevent unauthorised external actions.
22. Audit history records execution attempts.

Use automated tests where possible.

Do not claim a test passed unless you actually ran it.

PART 16 — FINAL DELIVERY

I want the actual implementation.

Deliver:

1. Complete updated project source.
2. All required source files.
3. Database schemas and migrations.
4. Working daily task engine.
5. Telegram content-intake system.
6. Brand intelligence system.
7. Specialist agent architecture.
8. SEO/GEO intelligence engine.
9. Integration framework.
10. Working frontend.
11. Backend.
12. API routes.
13. Environment configuration template.
14. Installation instructions.
15. Deployment instructions.
16. Testing instructions.
17. Comprehensive system documentation.
18. Full task taxonomy.

Do not only send me a report describing what should be built.

Build it.

If the project is too large for one response, work in implementation phases while maintaining the same repository and architecture. Do not discard completed work between phases.

For each phase, provide:

- Files created.
- Files modified.
- Features implemented.
- Tests executed.
- Test results.
- Remaining dependencies.
- Exact next implementation step.

IMPORTANT FINAL INSTRUCTION

I want Biko to function like a real digital marketing department.

I should be able to send it source material through Telegram, choose a brand, receive professionally personalised marketing content, open Today's Work, execute tasks, coordinate specialist agents, research competitors, build SEO strategies, create campaigns, monitor performance and manage approved execution from one connected system.

The system must do real work wherever the necessary tools, credentials and permissions are available.

Where an integration or credential is missing, clearly identify it and provide the exact setup required. Never fake a successful operation.

Start by inspecting the existing project, then implement the complete system. Do not stop at planning.
````

```

---

# Part 5. Biko Markets OS Final Handoff, v1.0 (verbatim)

```
### `8fa8ba1d-attachment.txt`

````text
Biko Markets OS — Final Handoff

Version 1.0 · Compiled spec for build · Web + Telegram

---

1. What we're building

Biko Markets OS is the single internal operating system for Biko Markets — a digital marketing company. Every person at the company logs into it daily. Every client lives in it. Every campaign, deliverable, experiment, approval, hour, and invoice is tracked inside it. An agent layer (specialist AI agents) works inside the OS under risk-tiered human supervision. The website is the hub of the work.

It runs on two surfaces:

· Web app — depth: strategy, finance, pipeline, reports, settings
· Telegram (bot + Mini App) — presence: approvals, alerts, quick lookups, time logging on the move

One gateway. One domain model. Two clients.

Deliberate non-goal: Biko Markets OS is the spine, not the whole body. It integrates with tools of record (GA4, HubSpot, Klaviyo, Google Ads, Figma, Xero, etc.) rather than replacing them.

---

2. Product principles

1. Human-supervised autonomy. The agent proposes; humans decide by risk tier.
2. Website is the hub. Every marketing function drives to, converts on, measures, or feeds back into the site.
3. One source of truth. No shadow knowledge bases, no second CRM.
4. Surface-aware. Decision work → Telegram. Depth work → Web. Never duplicate.
5. Everything green. Every marketer task has a home: in-OS module, integration, or explicit human-only label with OS as the record.
6. Biko identity baked in. Brand voice, playbooks, client brand kits live in /knowledge and every agent draft cites them.

---

3. Personas & RBAC

Role Home screen shows Scope
Owner / MD Revenue, utilization, at-risk clients, pipeline, P&L, today's approvals All
Account Director / Manager My clients' health, QBRs due, scope burn, escalations Assigned clients
Strategist Active experiments, campaign performance, drafts to review Assigned clients
Specialist (SEO/Paid/Content/Social) My queue, drafts, anomalies, my time Assigned work
Designer / Developer Deliverables due, creative reviews Assigned work
Finance / Ops Invoices, AR aging, utilization, client profitability Financial data
Freelancer Assigned tasks, time log, deliverables Narrow scope
Client (portal) Their reports, deliverables, approvals Single client

RBAC is per module, per client, per action. Enforced at the gateway, mirrored in both surfaces.

---

4. The digital marketer job map — everything green

89 tasks across 11 categories. 59 in-OS, 21 integrated, 9 human-only. Zero red.

Category Total ✅ In-OS 🔗 Integrated 👤 Human
A. Website (the hub) 17 10 5 2
B. SEO & Content 10 6 2 2
C. Paid acquisition 8 5 3 0
D. Lifecycle / CRM 8 4 4 0
E. Social & community 6 4 0 2
F. Analytics & measurement 8 5 3 0
G. CRO & experimentation 6 5 1 0
H. Brand & creative 6 4 1 2
I. Strategy & planning 6 5 0 1
J. Tech & compliance 8 6 2 0
K. Collaboration & reporting 6 5 0 1
Total 89 59 21 9

Category A — Website — is largest on purpose. It is the hub: site strategy, landing pages, technical SEO, on-page SEO, Core Web Vitals, tracking/GA4/GTM, conversion goals, forms, consent, accessibility, broken links, hreflang. All owned by the OS or integrated (Ahrefs, PageSpeed, GTM, HubSpot).

The 9 human-only items are: brand positioning, creative direction, digital PR, backlink outreach (relationship-led), real-time community replies, crisis comms, QBR delivery, referral program strategy, and website dev work. The OS drafts, logs, and links all of them — no orphan work.

The 21 integrated tools: GA4, GTM, Google Ads, Meta Ads, LinkedIn Ads, TikTok Ads, HubSpot, Salesforce, Klaviyo, Braze, Ahrefs, Semrush, WordPress, Webflow, Figma, Canva, Buffer, Sprout, Xero, QuickBooks, Slack.

---

5. Module map — 23 routes

```
/                     Command Center     Role-adaptive pulse
/clients              Clients            Accounts, contacts, health, brand kit
/clients/:id          Client detail      Overview / Scope / Work / Website / Campaigns / Reports / Time / Billing / Approvals
/engagements          Engagements        Retainers, scope, hours burned, profitability
/work                 Work               Projects, deliverables, tasks, kanban
/campaigns            Campaigns          Cross-channel live campaigns
/experiments          Experiments        Hypothesis, status, guardrails, results
/agents               Agents             Specialist agent health, queue, errors
/recommendations      Recommendations    Full agent output queue
/approvals            Approvals          Risk-tiered inbox (T1/T2/T3)
/reports              Reports            Client reports, QBRs, drafts
/pipeline             Pipeline           Prospects, proposals, pitches, win/loss
/people               People             Team, roles, capacity, utilization
/time                 Time               Timesheets, approvals, utilization
/billing              Billing            Invoices, AR aging, scope reconciliation
/finance              Finance            Revenue, client P&L, retainer margin
/knowledge            Knowledge          Playbooks, SOPs, brand kits, templates
/integrations         Integrations       Connection health, scopes, rate limits
/guardrails           Guardrails         Budget caps, brand rules, kill switch
/audit                Audit              Immutable action log
/decisions            Decisions          Decision log tied to experiments & clients
/evals                Evals              Agent quality, approval rate, edit distance, uplift
/settings             Settings           Roles, permissions, notifications, env
```

---

6. Agent layer — how the bot fits inside the OS

The agent layer is not a separate product. It lives as these routes:

· /agents — health of each specialist agent (analytics, SEO, content, paid, lifecycle, social, ops)
· /recommendations — proposed actions with action, rationale, expected impact, confidence, risk tier
· /approvals — risk-tiered decision inbox
· /experiments — experiment queue and results
· /guardrails — the rails it operates inside
· /audit — every action it took
· /decisions — the memory it builds

Risk tiers (enforced everywhere — web, bot, mini app):

Tier Autonomy Examples
T0 Auto (read/analyze only) Dashboards, anomaly detection
T1 Auto into queue Drafts, audits, recommendations
T2 Approval or notify Publish/schedule, minor bid changes
T3 Mandatory approval (2FA) Budget shifts, public claims, crisis comms, kill switch
T4 Forbidden Spam, fake engagement, PII misuse, unauthorized spend

The bot never touches /clients, /engagements, /finance, /pipeline, /people, /time directly — it reads context to inform recommendations. Humans own relationships, money, and strategy.

---

7. Tech stack & repo structure

Single Vite repo, two shells; bot is a separate Node service.

Frontend (this repo)

Layer Choice
Build Vite (existing)
UI React 19 + TypeScript (existing)
Routing react-router-dom — splits on /tg/*
Server state @tanstack/react-query
Client state zustand
Contracts zod — parse every gateway response
Styling Tailwind + shadcn/ui
Forms react-hook-form + zodResolver
Charts recharts
Tables @tanstack/react-table
Mocks msw
Tests vitest + @testing-library/react + playwright
Lint recommendedTypeChecked + strictTypeChecked

Structure

```
src/
  app/
    router.tsx                 splits on /tg/*
    providers.tsx              QueryClient, Theme, Auth, ErrorBoundary
    layouts/
      WebShell.tsx             23 modules, sidebar
      TelegramShell.tsx        5 tabs, mobile, WebApp SDK
    telegram/
      WebAppProvider.tsx
      theme.ts                 tg themeParams → design tokens
      haptics.ts
      mainButton.ts
      backButton.ts
  features/                    23 modules, each with desktop + mobile variant
    telegram/
      pulse/ approvals/ queue/ clients/ me/
  entities/                    ~20 domain entities (schema, queries, components)
  shared/
    api/
      gateway.ts               single fetch wrapper
      telegram.ts              /telegram/* endpoints
    contracts/                 zod schemas
    notifications/
      templates.ts             one spec, three renderers
    ui/
      desktop/                 DataTable, Chart, Toolbar
      mobile/                  Card, BottomSheet, SwipeCard, ListRow
  mocks/                       MSW handlers + fixtures
  types/
```

Backend bot (separate folder)

```
bot/                           biko-markets-bot (Node + grammY)
  src/
    index.ts
    commands/                  /start /pulse /client /queue /log /approvals /ar /kill /pause /settings /help
    callbacks/                 approve: reject: details: snooze:
    notifications/             push templates per type
    auth/                      initData HMAC validation, account linking
    cron/                      digest, deadline, AR reminders
    gateway/                   client to Biko gateway
```

Env (Vite-native, no secrets)

```env
VITE_GATEWAY_URL=
VITE_AUTH_AUTHORITY=
VITE_APP_ENV=development|staging|production
VITE_FEATURE_TIER2_APPROVALS=false
VITE_FEATURE_SOCIAL_DRAFTS=false
```

All platform secrets (Ads OAuth, HubSpot token, LLM keys) live on the gateway, never client-side.

---

8. Core contracts (zod — drop into shared/contracts/)

```ts
export const Agent = z.enum([
  'analytics','seo','content','paid','lifecycle','social','ops'
]);
export const RiskTier = z.enum(['T0','T1','T2','T3','T4']);
export const Surface = z.enum(['web','telegram_bot','telegram_mini_app']);

export const Client = z.object({
  id: z.string(), name: z.string(), industry: z.string().optional(),
  status: z.enum(['active','paused','churned','prospect']),
  brandKitId: z.string(), healthScore: z.number().min(0).max(100),
  ownerId: z.string(), retainer: z.number().optional(),
});

export const Engagement = z.object({
  id: z.string(), clientId: z.string(), scope: z.string(),
  hoursAllocated: z.number(), hoursBurned: z.number(),
  monthlyFee: z.number(), start: z.string().datetime(), end: z.string().datetime().optional(),
});

export const Recommendation = z.object({
  id: z.string(), agent: Agent, clientId: z.string().optional(),
  title: z.string(), action: z.string(), rationale: z.string(),
  expectedImpact: z.object({ metric: z.string(), delta: z.number(), unit: z.string() }),
  cost: z.number().optional(),
  confidence: z.number().min(0).max(1),
  riskTier: RiskTier, requiresApproval: z.boolean(),
  status: z.enum(['proposed','approved','rejected','executed','failed']),
  createdAt: z.string().datetime(),
});

export const ApprovalDecision = z.object({
  recommendationId: z.string(),
  decision: z.enum(['approve','reject']),
  reason: z.string().min(3),
  actorId: z.string(), surface: Surface,
});

export const LinkedSession = z.object({
  id: z.string(), userId: z.string(), telegramId: z.string(),
  telegramUsername: z.string().optional(),
  linkedAt: z.string().datetime(), lastSeenAt: z.string().datetime(),
});

export const NotificationPref = z.object({
  userId: z.string(),
  type: z.enum([
    'anomaly','approval_t1','approval_t2','approval_t3','mention',
    'deadline','invoice_paid','client_at_risk','kill_switch','weekly_digest'
  ]),
  channel: z.enum(['web','telegram','both','none']),
  loudness: z.enum(['silent','normal','loud']),
});

export const BotAction = z.discriminatedUnion('kind', [
  z.object({ kind: z.literal('approve'), recommendationId: z.string(), reason: z.string().optional() }),
  z.object({ kind: z.literal('reject'),  recommendationId: z.string(), reason: z.string().min(3) }),
  z.object({ kind: z.literal('snooze'),  type: z.string(), until: z.string().datetime() }),
  z.object({ kind: z.literal('log_time'), clientId: z.string(), hours: z.number(), activity: z.string() }),
]);
```

Additional entities for later phases: Project, Deliverable, Task, Campaign, Experiment, Decision, Report, Proposal, TeamMember, TimeEntry, Invoice, Integration, Guardrail, AuditEvent, Website, Page, SiteAudit, SEOIssue, CoreWebVitals, TrackingSetup, ConsentState.

---

9. Gateway API surface

```
GET  /pulse
GET  /recommendations?agent=&riskTier=&status=&clientId=
POST /recommendations/:id/approve
POST /recommendations/:id/reject
GET  /experiments
POST /experiments
GET  /agents
GET  /clients
GET  /clients/:id
GET  /clients/:id/website
GET  /engagements
GET  /work
GET  /campaigns
GET  /reports
GET  /pipeline
GET  /people
GET  /time
POST /time
GET  /billing
GET  /finance
GET  /knowledge
GET  /integrations
GET  /guardrails
PATCH /guardrails/:id
POST /guardrails/kill-switch
GET  /audit?from=&to=&agent=&surface=
GET  /decisions
GET  /evals
POST /telegram/link
POST /telegram/action          (BotAction union)
GET  /telegram/pulse
GET  /telegram/approvals
```

shared/api/gateway.ts is the only file that calls fetch. Every hook goes through it. One place for auth, retries, tracing, and MSW swap.

---

10. Auth & security

· Web: SSO (Biko SSO or Okta/Google) → short-lived JWT → gateway validates per RBAC.
· Telegram linking: Web Settings → Connect Telegram → one-time token (5 min TTL) → deep link t.me/bikomarkets_bot?start=<token> → bot validates → links TeamMember.telegramId.
· Bot → Gateway: every call carries X-Telegram-Init-Data; gateway validates HMAC via bot token. Same RBAC as web.
· Mini App → Gateway: initData validated by gateway → short-lived JWT.
· Risk tiers apply identically on all surfaces. T3 requires two-step confirm; kill switch requires typed acknowledgment (KILL ACKNOWLEDGE).
· No secrets in bot or browser. All client/platform keys stay on the gateway.
· Audit every action with surface: web | telegram_bot | telegram_mini_app.

---

11. UI/UX standards

Web

· ⌘K command palette across all 23 modules + "Open in Telegram" shareable items.
· Deep-link format: bikomarkets.com/recommendations/:id?surface=tg → shows "Sent from Telegram · Open in app" banner.
· Live sync via SSE: approvals made in Telegram appear in web with toast "Sarah approved from Telegram · 2m ago".
· Responsive to iPad Mini; phone widths show QR "Open in Telegram" prompt.
· Role-based home surfaces "Today's Telegram activity" card for Owners/AMs.
· Settings → Notifications: role × type × channel (Web/Telegram/Both) × loudness matrix.

Telegram bot

· Commands: /start, /pulse, /client <name>, /queue, /log <time> <client> <activity>, /approvals, /ar, /kill, /pause, /settings, /help.
· Approval message format:

```
🚨 Approval needed — T2
Client: Acme Co · Agent: paid
Action: Raise Google Ads daily budget $400 → $550
Impact: +18% conv (est.), +$4,500 spend/mo
Confidence: 0.78 · Cost: $4,500/mo
Rationale: CTR 3.1% (vs 1.9% target), 14d conv rate +22%.

[ ✅ Approve ]  [ ❌ Reject ]
[ 📊 Details ]  [ ⏸ Snooze 1h ]
```

· Details → Mini App deep link t.me/bikomarkets_bot/app?startapp=rec_123.
· Reject → second message with preset reasons + "Other" → force-reply. Every rejection logged.
· T3 → inline confirm → Mini App → confirm again.
· Kill switch → /kill → "Type KILL ACKNOWLEDGE" → confirm.

Mini App

· Served from same Vite build at /tg/*. Loaded via window.Telegram.WebApp.
· 5 bottom-nav tabs: Pulse · Approvals · Queue · Clients · Me.
· Swipe-card approvals: left reject, right approve, tap for details.
· Uses themeParams (auto light/dark), MainButton, BackButton, HapticFeedback, showConfirm, expand().
· No horizontal scroll, no tables. Cards + summary numbers + "View on web" link.

---

12. Notification system

One template per type, rendered in three channels:

```
template:
  title
  bodyLines[]        max 3
  fields[]           impact, confidence, risk tier
  actions[]          approve, reject, details, snooze
  deepLink           web URL
  loudness           silent | normal | loud
```

Notification types & default audience:

Type Audience Loudness
Anomaly (T0/T1) Assigned specialist Silent
Approval T1 Assignee Normal
Approval T2 Assignee + AM Normal
Approval T3 Owner + AM + specialist Loud (repeat until actioned)
Mention Mentioned user Normal
Deadline Assignee Normal
Invoice paid Owner + Finance Silent
Client at-risk Owner + AM Loud
Kill switch engaged Everyone Broadcast, pinned
Weekly digest Per role (Mon 08:00) Silent

Defined once in shared/notifications/templates.ts. Bot, web toast, and mini app card render the same spec.

---

13. Build phases

Phase 0 — Foundations (1 week)

· Dual shell (WebShell, TelegramShell), router split, MSW, ESLint strict.
· TelegramShell working inside real Telegram WebView with theme + haptics.
· Exit: app boots in both surfaces.

Phase 1 — Identity + Approvals (3 weeks)

· Web: Clients, Engagements, Work, Approvals, Audit.
· Bot: /start, /pulse, /approvals, inline approve/reject callbacks.
· Mini App: Pulse, Approvals, Me.
· Exit: Owner approves from phone while dashboards open on web; SSE sync proves itself.

Phase 2 — Money (3 weeks)

· Web: Time, Billing, Finance.
· Bot: /log, /ar, deadline reminders.
· Mini App: time timer + log form.
· Exit: client profitability visible in web; time logged on the move.

Phase 3 — Growth (3 weeks)

· Web: Pipeline, Reports/QBRs, People, Website module.
· Bot: /client, mention notifications, weekly digest.
· Mini App: clients read-only, QBR open link.
· Exit: Biko runs sales and delivery from one OS; website is first-class.

Phase 4 — Intelligence & rails (3 weeks)

· Experiments, Decisions, Evals, Guardrails, Integrations deep, Knowledge.
· Bot: /kill with 2FA, experiment alerts.
· Mini App: guardrails view, T3 confirms.
· Client portal (read-only).
· Exit: full agent-in-the-loop with audit trail across both surfaces.

Total: ~13 weeks to full Biko Markets OS.

---

14. Success metrics

Metric Target
Time saved per marketer per week ≥ 6 hours
Approval rate & edit distance on agent drafts ≥ 80% approval, ≤ 15% edit
Alert precision / recall ≥ 85% / ≥ 95%
Experiment win rate Tracked, improving QoQ
CAC / ROAS / pipeline impact Tracked per client
Error / overspend / brand-safety incidents 0 per quarter
Notification response time (Telegram) ≤ 10 min for T2/T3
Adoption by module 100% by Phase 4
Decision-log completeness 100% of experiments linked

---

15. Out of scope (by design — not red)

Not in OS Lives instead
Website development Dev repo + /work tracks delivery
Video editing Editing tools + /work
Real-time crisis response /decisions + /guardrails kill switch (human-led)
Community real-time replies Native apps; OS drafts + logs
Payroll / HR HR system; OS reads costs for P&L
Accounting Xero / QuickBooks
Client website hosting Monitored via /integrations

These are tracked, integrated, or logged by the OS — never orphaned.

---

16. What to build first

The single highest-leverage drop is Phase 0 + Phase 1 scaffold:

1. README.md rewritten as Biko Markets OS — Web & Telegram
2. src/app/router.tsx + providers.tsx + WebShell.tsx + TelegramShell.tsx — 23 routes stubbed, role-based nav both surfaces
3. src/shared/contracts/ — Client, Engagement, Recommendation, ApprovalDecision, LinkedSession, NotificationPref, BotAction
4. src/shared/api/gateway.ts — single fetch wrapper + TanStack Query hooks
5. src/mocks/handlers.ts — MSW fixtures for Clients, Engagements, Work, Recommendations, Approvals
6. src/shared/notifications/templates.ts — one spec, three renderers
7. src/app/roles.ts — RBAC matrix per role per module
8. bot/src/index.ts + commands + callbacks — grammY skeleton wiring to gateway
9. eslint.config.js — upgraded to recommendedTypeChecked + strictTypeChecked

That drop makes the app boot in both surfaces with role-based nav, real contracts, live mock data, and a working bot skeleton. Phase 1 feature folders (Clients, Engagements, Work, Approvals) slot in immediately after.

---

Handoff summary

· Product: Biko Markets OS — the operating system of a digital marketing company. Web + Telegram.
· Scope: 89 marketer tasks, all green (59 in-OS, 21 integrated, 9 human-only).
· Website: the hub — first-class module from Phase 3, scaffolds earlier.
· Agent layer: lives inside the OS, risk-tiered, human-supervised, audited on every surface.
· Surfaces: Web for depth, Telegram bot + Mini App for presence. One gateway, one truth.
· Stack: Vite + React 19 + TS + TanStack Query + zod + Tailwind/shadcn + MSW + grammY bot. Existing template unchanged.
· Timeline: ~13 weeks across 4 phases.
· First action: build Phase 0 + Phase 1 scaffold (the 9 items above).

Say the word and I'll generate the Phase 0 + Phase 1 code drop as real files, ready to paste into this Vite repo.
````

```

---

# Part 6. Biko Markets OS Final Handoff, v1.1 (corrected, verbatim)

```
### `Biko_Markets_OS_Final_Handoff.md`

````markdown
# Biko Markets OS: Final Handoff

**Version 1.1 (reviewed and corrected) · Compiled spec for build · Web + Telegram**

---

## 1. What we're building

Biko Markets OS is the single internal operating system for Biko Markets, a digital marketing company. Every person at the company logs in daily. Every client lives in it. Every campaign, deliverable, experiment, approval, hour, and invoice is tracked inside it. An agent layer of specialist AI agents works inside the OS under risk-tiered human supervision. The website is the hub of the work.

It runs on two surfaces:

- **Web app:** depth. Strategy, finance, pipeline, reports, settings.
- **Telegram (bot + Mini App):** presence. Approvals, alerts, quick lookups, time logging on the move.

One gateway. One domain model. Two clients.

**Deliberate non-goal:** Biko Markets OS is the spine, not the whole body. It integrates with tools of record (GA4, HubSpot, Klaviyo, Google Ads, Figma, Xero, etc.) rather than replacing them.

---

## 2. Product principles

1. **Human-supervised autonomy.** The agent proposes; humans decide by risk tier.
2. **Website is the hub.** Every marketing function drives to, converts on, measures, or feeds back into the site.
3. **One source of truth.** No shadow knowledge bases, no second CRM.
4. **Surface-aware.** Decision work goes to Telegram. Depth work goes to Web. Never duplicate.
5. **Everything green.** Every marketer task has a home: an in-OS module, an integration, or an explicit human-only label with the OS as the record.
6. **Biko identity baked in.** Brand voice, playbooks, and client brand kits live in `/knowledge`, and every agent draft cites them.

---

## 3. Personas and RBAC

| Role | Home screen shows | Scope |
|---|---|---|
| Owner / MD | Revenue, utilization, at-risk clients, pipeline, P&L, today's approvals | All |
| Account Director / Manager | My clients' health, QBRs due, scope burn, escalations | Assigned clients |
| Strategist | Active experiments, campaign performance, drafts to review | Assigned clients |
| Specialist (SEO / Paid / Content / Social) | My queue, drafts, anomalies, my time | Assigned work |
| Designer / Developer | Deliverables due, creative reviews | Assigned work |
| Finance / Ops | Invoices, AR aging, utilization, client profitability | Financial data |
| Freelancer | Assigned tasks, time log, deliverables | Narrow scope |
| Client (portal) | Their reports, deliverables, approvals | Single client |

RBAC is applied per module, per client, and per action. It is enforced at the gateway and mirrored in both surfaces.

---

## 4. The digital marketer job map: everything green

89 tasks across 11 categories: 59 in-OS, 21 integrated, 9 human-only. Zero red.

| Category | Total | ✅ In-OS | 🔗 Integrated | 👤 Human |
|---|---|---|---|---|
| A. Website (the hub) | 17 | 10 | 5 | 2 |
| B. SEO & Content | 10 | 6 | 2 | 2 |
| C. Paid acquisition | 8 | 5 | 3 | 0 |
| D. Lifecycle / CRM | 8 | 4 | 4 | 0 |
| E. Social & community | 6 | 4 | 0 | 2 |
| F. Analytics & measurement | 8 | 5 | 3 | 0 |
| G. CRO & experimentation | 6 | 5 | 1 | 0 |
| H. Brand & creative | 6 | 4 | 1 | 1 |
| I. Strategy & planning | 6 | 5 | 0 | 1 |
| J. Tech & compliance | 8 | 6 | 2 | 0 |
| K. Collaboration & reporting | 6 | 5 | 0 | 1 |
| **Total** | **89** | **59** | **21** | **9** |

**Category A (Website)** is the largest on purpose. It is the hub: site strategy, landing pages, technical SEO, on-page SEO, Core Web Vitals, tracking (GA4/GTM), conversion goals, forms, consent, accessibility, broken links, and hreflang. All of it is owned by the OS or integrated (Ahrefs, GTM, HubSpot).

**The 9 human-only items** are:

1. Brand positioning (H)
2. Digital PR (B)
3. Backlink outreach, relationship-led (B)
4. Real-time community replies (E)
5. Crisis communications (E)
6. Referral program strategy (I)
7. QBR delivery (K)
8. Website development work (A)
9. Creative direction, which the OS briefs, reviews, and logs but a human directs (H)

The OS drafts, logs, and links all nine. No orphan work.

**The 21 integrated tools:** GA4, GTM, Google Ads, Meta Ads, LinkedIn Ads, TikTok Ads, HubSpot, Salesforce, Klaviyo, Braze, Ahrefs, Semrush, WordPress, Webflow, Figma, Canva, Buffer, Sprout, Xero, QuickBooks, Slack.

---

## 5. Module map: 23 routes

```
/                     Command Center     Role-adaptive pulse
/clients              Clients            Accounts, contacts, health, brand kit
/clients/:id          Client detail      Overview / Scope / Work / Website / Campaigns / Reports / Time / Billing / Approvals
/engagements          Engagements        Retainers, scope, hours burned, profitability
/work                 Work               Projects, deliverables, tasks, kanban
/campaigns            Campaigns          Cross-channel live campaigns
/experiments          Experiments        Hypothesis, status, guardrails, results
/agents               Agents             Specialist agent health, queue, errors
/recommendations      Recommendations    Full agent output queue
/approvals            Approvals          Risk-tiered inbox (T1/T2/T3)
/reports              Reports            Client reports, QBRs, drafts
/pipeline             Pipeline           Prospects, proposals, pitches, win/loss
/people               People             Team, roles, capacity, utilization
/time                 Time               Timesheets, approvals, utilization
/billing              Billing            Invoices, AR aging, scope reconciliation
/finance              Finance            Revenue, client P&L, retainer margin
/knowledge            Knowledge          Playbooks, SOPs, brand kits, templates
/integrations         Integrations       Connection health, scopes, rate limits
/guardrails           Guardrails         Budget caps, brand rules, kill switch
/audit                Audit              Immutable action log
/decisions            Decisions          Decision log tied to experiments and clients
/evals                Evals              Agent quality, approval rate, edit distance, uplift
/settings             Settings           Roles, permissions, notifications, environment
```

---

## 6. Agent layer: how the bot fits inside the OS

The agent layer is not a separate product. It lives in these routes:

- **/agents:** health of each specialist agent (analytics, SEO, content, paid, lifecycle, social, ops)
- **/recommendations:** proposed actions with action, rationale, expected impact, confidence, and risk tier
- **/approvals:** risk-tiered decision inbox
- **/experiments:** experiment queue and results
- **/guardrails:** the rails it operates inside
- **/audit:** every action it took
- **/decisions:** the memory it builds

**Risk tiers** (enforced everywhere: web, bot, Mini App):

| Tier | Autonomy | Examples |
|---|---|---|
| T0 | Auto (read/analyze only) | Dashboards, anomaly detection |
| T1 | Auto into queue | Drafts, audits, recommendations |
| T2 | Approval or notify | Publish/schedule, minor bid changes |
| T3 | Mandatory approval, 2FA, and two-step confirm | Budget shifts, public claims, crisis comms, kill switch |
| T4 | Forbidden | Spam, fake engagement, PII misuse, unauthorized spend |

**Bot write boundaries.** The bot never writes directly to `/clients`, `/engagements`, `/finance`, `/pipeline`, or `/people`. It reads those for context to inform recommendations. Its only writes are:

- `approve`, `reject`, and `snooze` actions on recommendations
- `log_time` entries, which land in `/time`

Every write goes through the gateway, is validated against RBAC, and is written to `/audit`. Humans own relationships, money, and strategy.

---

## 7. Tech stack and repo structure

One Vite repo with two shells. The bot is a separate Node service.

### Frontend (this repo)

| Layer | Choice |
|---|---|
| Build | Vite (existing) |
| UI | React 19 + TypeScript (existing) |
| Routing | react-router-dom, splits on `/tg/*` |
| Server state | @tanstack/react-query |
| Client state | zustand |
| Contracts | zod, parse every gateway response |
| Styling | Tailwind + shadcn/ui |
| Forms | react-hook-form + zodResolver |
| Charts | recharts |
| Tables | @tanstack/react-table |
| Mocks | msw |
| Tests | vitest + @testing-library/react + playwright |
| Lint | recommendedTypeChecked + strictTypeChecked |

### Structure

```
src/
  app/
    router.tsx                 splits on /tg/*
    providers.tsx              QueryClient, Theme, Auth, ErrorBoundary
    layouts/
      WebShell.tsx             23 modules, sidebar
      TelegramShell.tsx        5 tabs, mobile, WebApp SDK
    telegram/
      WebAppProvider.tsx
      theme.ts                 tg themeParams → design tokens
      haptics.ts
      mainButton.ts
      backButton.ts
  features/                    23 modules, each with desktop + mobile variant
    telegram/
      pulse/ approvals/ queue/ clients/ me/
  entities/                    ~20 domain entities (schema, queries, components)
  shared/
    api/
      gateway.ts               single fetch wrapper
      telegram.ts              /telegram/* endpoints
    contracts/                 zod schemas
    notifications/
      templates.ts             one spec, three renderers
    ui/
      desktop/                 DataTable, Chart, Toolbar
      mobile/                  Card, BottomSheet, SwipeCard, ListRow
  mocks/                       MSW handlers + fixtures
  types/
```

### Backend bot (separate folder)

```
bot/                           biko-markets-bot (Node + grammY)
  src/
    index.ts
    commands/                  /start /pulse /client /queue /log /approvals /ar /kill /pause /settings /help
    callbacks/                 approve: reject: details: snooze:
    notifications/             push templates per type
    auth/                      initData HMAC validation, account linking
    cron/                      digest, deadline, AR reminders
    gateway/                   client to Biko gateway
```

### Environment (Vite-native, no secrets)

```env
VITE_GATEWAY_URL=
VITE_AUTH_AUTHORITY=
VITE_APP_ENV=development|staging|production
VITE_FEATURE_TIER2_APPROVALS=false
VITE_FEATURE_SOCIAL_DRAFTS=false
```

All platform secrets (Ads OAuth, HubSpot token, LLM keys) live on the gateway, never client-side.

---

## 8. Core contracts (zod, to live in `shared/contracts/`)

```ts
import { z } from 'zod';

export const Agent = z.enum([
  'analytics', 'seo', 'content', 'paid', 'lifecycle', 'social', 'ops',
]);
export const RiskTier = z.enum(['T0', 'T1', 'T2', 'T3', 'T4']);
export const Surface = z.enum(['web', 'telegram_bot', 'telegram_mini_app']);

export const Client = z.object({
  id: z.string(),
  name: z.string(),
  industry: z.string().optional(),
  status: z.enum(['active', 'paused', 'churned', 'prospect']),
  brandKitId: z.string(),
  healthScore: z.number().min(0).max(100),
  ownerId: z.string(),
  retainer: z.number().optional(),
});

export const Engagement = z.object({
  id: z.string(),
  clientId: z.string(),
  scope: z.string(),
  hoursAllocated: z.number(),
  hoursBurned: z.number(),
  monthlyFee: z.number(),
  start: z.string().datetime(),
  end: z.string().datetime().optional(),
});

export const Recommendation = z.object({
  id: z.string(),
  agent: Agent,
  clientId: z.string().optional(),
  title: z.string(),
  action: z.string(),
  rationale: z.string(),
  expectedImpact: z.object({
    metric: z.string(),
    delta: z.number(),
    unit: z.string(),
  }),
  cost: z.number().optional(),
  confidence: z.number().min(0).max(1),
  riskTier: RiskTier,
  requiresApproval: z.boolean(),
  status: z.enum(['proposed', 'approved', 'rejected', 'executed', 'failed']),
  createdAt: z.string().datetime(),
});

// Reason is required for reject, optional for approve.
export const ApprovalDecision = z.discriminatedUnion('decision', [
  z.object({
    recommendationId: z.string(),
    decision: z.literal('approve'),
    reason: z.string().min(3).optional(),
    actorId: z.string(),
    surface: Surface,
  }),
  z.object({
    recommendationId: z.string(),
    decision: z.literal('reject'),
    reason: z.string().min(3),
    actorId: z.string(),
    surface: Surface,
  }),
]);

export const LinkedSession = z.object({
  id: z.string(),
  userId: z.string(),
  telegramId: z.string(),
  telegramUsername: z.string().optional(),
  linkedAt: z.string().datetime(),
  lastSeenAt: z.string().datetime(),
});

export const NotificationPref = z.object({
  userId: z.string(),
  type: z.enum([
    'anomaly', 'approval_t1', 'approval_t2', 'approval_t3', 'mention',
    'deadline', 'invoice_paid', 'client_at_risk', 'kill_switch', 'weekly_digest',
  ]),
  channel: z.enum(['web', 'telegram', 'both', 'none']),
  loudness: z.enum(['silent', 'normal', 'loud']),
});

export const BotAction = z.discriminatedUnion('kind', [
  z.object({
    kind: z.literal('approve'),
    recommendationId: z.string(),
    reason: z.string().optional(),
  }),
  z.object({
    kind: z.literal('reject'),
    recommendationId: z.string(),
    reason: z.string().min(3),
  }),
  z.object({
    kind: z.literal('snooze'),
    type: z.string(),
    until: z.string().datetime(),
  }),
  z.object({
    kind: z.literal('log_time'),
    clientId: z.string(),
    hours: z.number(),
    activity: z.string(),
  }),
]);
```

**Additional entities for later phases:** Project, Deliverable, Task, Campaign, Experiment, Decision, Report, Proposal, TeamMember, TimeEntry, Invoice, Integration, Guardrail, AuditEvent, Website, Page, SiteAudit, SEOIssue, CoreWebVitals, TrackingSetup, ConsentState.

---

## 9. Gateway API surface

```
GET    /pulse
GET    /recommendations?agent=&riskTier=&status=&clientId=
POST   /recommendations/:id/approve
POST   /recommendations/:id/reject
GET    /experiments
POST   /experiments
GET    /agents
GET    /clients
GET    /clients/:id
GET    /clients/:id/website
GET    /engagements
GET    /work
GET    /campaigns
GET    /reports
GET    /pipeline
GET    /people
GET    /time
POST   /time
GET    /billing
GET    /finance
GET    /knowledge
GET    /integrations
GET    /guardrails
PATCH  /guardrails/:id
POST   /guardrails/kill-switch
GET    /audit?from=&to=&agent=&surface=
GET    /decisions
GET    /evals
POST   /telegram/link
POST   /telegram/action          (BotAction union)
GET    /telegram/pulse
GET    /telegram/approvals
```

`shared/api/gateway.ts` is the only file that calls `fetch`. Every hook goes through it, which gives one place for auth, retries, tracing, and the MSW swap.

---

## 10. Auth and security

- **Web:** SSO (Biko SSO, Okta, or Google) issues a short-lived JWT. The gateway validates it against RBAC.
- **Telegram linking:** Web Settings → Connect Telegram → one-time token (5-minute TTL) → deep link `t.me/bikomarkets_bot?start=<token>` → bot validates the token → links `TeamMember.telegramId`.
- **Bot → Gateway:** every call carries `X-Telegram-Init-Data`. The gateway validates the HMAC using the bot token. Same RBAC as web.
- **Mini App → Gateway:** initData is validated by the gateway, which then issues a short-lived JWT.
- **Risk tiers** apply identically on all surfaces. T3 requires mandatory approval, 2FA, and a two-step confirm. The kill switch requires typed acknowledgment (`KILL ACKNOWLEDGE`).
- **No secrets in the bot or the browser.** All client and platform keys stay on the gateway.
- **Audit every action** with `surface: web | telegram_bot | telegram_mini_app`.

---

## 11. UI/UX standards

### Web

- ⌘K command palette across all 23 modules, plus "Open in Telegram" shareable items.
- Deep-link format: `bikomarkets.com/recommendations/:id?surface=tg` shows a "Sent from Telegram · Open in app" banner.
- Live sync via SSE: approvals made in Telegram appear on web with a toast such as "Sarah approved from Telegram · 2m ago".
- Responsive to iPad Mini. Phone widths show a QR "Open in Telegram" prompt.
- Role-based home surfaces a "Today's Telegram activity" card for Owners and AMs.
- Settings → Notifications: a role × type × channel (Web / Telegram / Both) × loudness matrix.

### Telegram bot

- **Commands:** `/start`, `/pulse`, `/client <name>`, `/queue`, `/log <time> <client> <activity>`, `/approvals`, `/ar`, `/kill`, `/pause`, `/settings`, `/help`.
- **Approval message format:**

```
🚨 Approval needed — T2
Client: Acme Co · Agent: paid
Action: Raise Google Ads daily budget $400 → $550
Impact: +18% conv (est.), +$4,500 spend/mo
Confidence: 0.78 · Cost: $4,500/mo
Rationale: CTR 3.1% (vs 1.9% target), 14d conv rate +22%.

[ ✅ Approve ]  [ ❌ Reject ]
[ 📊 Details ]  [ ⏸ Snooze 1h ]
```

- **Details** opens the Mini App deep link `t.me/bikomarkets_bot/app?startapp=rec_123`.
- **Reject** sends a second message with preset reasons plus "Other", which opens a force-reply. Every rejection is logged.
- **T3** shows an inline confirm, then the Mini App, then a second confirm.
- **Kill switch:** `/kill` → "Type KILL ACKNOWLEDGE" → confirm.

### Mini App

- Served from the same Vite build at `/tg/*`. Loaded via `window.Telegram.WebApp`.
- Five bottom-nav tabs: **Pulse · Approvals · Queue · Clients · Me**.
- Swipe-card approvals: left to reject, right to approve, tap for details.
- Uses themeParams (automatic light/dark), MainButton, BackButton, HapticFeedback, showConfirm, and expand().
- No horizontal scroll, no tables. Cards, summary numbers, and a "View on web" link.

---

## 12. Notification system

One template per type, rendered across three channels:

```
template:
  title
  bodyLines[]        max 3
  fields[]           impact, confidence, risk tier
  actions[]          approve, reject, details, snooze
  deepLink           web URL
  loudness           silent | normal | loud
```

| Type | Audience | Loudness |
|---|---|---|
| Anomaly (T0/T1) | Assigned specialist | Silent |
| Approval T1 | Assignee | Normal |
| Approval T2 | Assignee + AM | Normal |
| Approval T3 | Owner + AM + specialist | Loud (repeats until actioned) |
| Mention | Mentioned user | Normal |
| Deadline | Assignee | Normal |
| Invoice paid | Owner + Finance | Silent |
| Client at-risk | Owner + AM | Loud |
| Kill switch engaged | Everyone | Broadcast, pinned |
| Weekly digest | Per role (Mon 08:00) | Silent |

Defined once in `shared/notifications/templates.ts`. The bot, the web toast, and the Mini App card all render the same spec.

---

## 13. Build phases

**Phase 0: Foundations (1 week)**
- Dual shell (WebShell, TelegramShell), router split, MSW, strict ESLint.
- TelegramShell working inside a real Telegram WebView with theme and haptics.
- **Exit:** the app boots on both surfaces.

**Phase 1: Identity + Approvals (3 weeks)**
- Web: Clients, Engagements, Work, Approvals, Audit.
- Bot: `/start`, `/pulse`, `/approvals`, inline approve/reject callbacks.
- Mini App: Pulse, Approvals, Me.
- **Exit:** the Owner approves from a phone while dashboards are open on web, and SSE sync proves itself.

**Phase 2: Money (3 weeks)**
- Web: Time, Billing, Finance.
- Bot: `/log`, `/ar`, deadline reminders.
- Mini App: time timer and log form.
- **Exit:** client profitability is visible on web, and time can be logged on the move.

**Phase 3: Growth (3 weeks)**
- Web: Pipeline, Reports/QBRs, People, Website module.
- Bot: `/client`, mention notifications, weekly digest.
- Mini App: clients read-only, QBR open link.
- **Exit:** Biko runs sales and delivery from one OS, and the website is first-class.

**Phase 4: Intelligence and rails (3 weeks)**
- Experiments, Decisions, Evals, Guardrails, Integrations (deep), Knowledge.
- Bot: `/kill` with 2FA, experiment alerts.
- Mini App: guardrails view, T3 confirms.
- Client portal (read-only).
- **Exit:** full agent-in-the-loop with an audit trail across both surfaces.

**Total: ~13 weeks to full Biko Markets OS.**

---

## 14. Success metrics

| Metric | Target |
|---|---|
| Time saved per marketer per week | ≥ 6 hours |
| Approval rate and edit distance on agent drafts | ≥ 80% approval, ≤ 15% edit |
| Alert precision / recall | ≥ 85% / ≥ 95% |
| Experiment win rate | Tracked, improving QoQ |
| CAC / ROAS / pipeline impact | Tracked per client |
| Error, overspend, and brand-safety incidents | 0 per quarter |
| Notification response time (Telegram) | ≤ 10 min for T2/T3 |
| Adoption by module | 100% by Phase 4 |
| Decision-log completeness | 100% of experiments linked |

---

## 15. Out of scope (by design)

| Not in OS | Lives instead |
|---|---|
| Website development | Dev repo; `/work` tracks delivery |
| Video editing | Editing tools; `/work` |
| Real-time crisis response | `/decisions` and the `/guardrails` kill switch (human-led) |
| Community real-time replies | Native apps; OS drafts and logs |
| Payroll / HR | HR system; OS reads costs for P&L |
| Accounting | Xero / QuickBooks |
| Client website hosting | Monitored via `/integrations` |

These are tracked, integrated, or logged by the OS. None are orphaned.

---

## 16. What to build first

The highest-leverage first drop is the Phase 0 + Phase 1 scaffold:

1. `README.md` rewritten as Biko Markets OS: Web & Telegram
2. `src/app/router.tsx`, `providers.tsx`, `WebShell.tsx`, `TelegramShell.tsx`: 23 routes stubbed, role-based nav on both surfaces
3. `src/shared/contracts/`: Client, Engagement, Recommendation, ApprovalDecision, LinkedSession, NotificationPref, BotAction
4. `src/shared/api/gateway.ts`: single fetch wrapper plus TanStack Query hooks
5. `src/mocks/handlers.ts`: MSW fixtures for Clients, Engagements, Work, Recommendations, Approvals
6. `src/shared/notifications/templates.ts`: one spec, three renderers
7. `src/app/roles.ts`: RBAC matrix per role per module
8. `bot/src/index.ts` + commands + callbacks: grammY skeleton wired to the gateway
9. `eslint.config.js`: upgraded to recommendedTypeChecked + strictTypeChecked

This drop makes the app boot on both surfaces with role-based nav, real contracts, live mock data, and a working bot skeleton. Phase 1 feature folders (Clients, Engagements, Work, Approvals) slot in immediately after.

---

## 17. Handoff summary

- **Product:** Biko Markets OS, the operating system of a digital marketing company. Web + Telegram.
- **Scope:** 89 marketer tasks, all green (59 in-OS, 21 integrated, 9 human-only).
- **Website:** the hub. A first-class module from Phase 3, with scaffolding earlier.
- **Agent layer:** lives inside the OS, risk-tiered, human-supervised, audited on every surface.
- **Surfaces:** Web for depth; Telegram bot and Mini App for presence. One gateway, one source of truth.
- **Stack:** Vite + React 19 + TypeScript + TanStack Query + zod + Tailwind/shadcn + MSW + grammY bot. Existing template unchanged.
- **Timeline:** ~13 weeks across 4 phases.
- **First action:** build the Phase 0 + Phase 1 scaffold (the 9 items in section 16).
````

```

---

# Part 7. Biko Markets OS scaffold, first attempt (superseded)

This is the complete file produced in Turn 3. It was built as a new project and does not use your existing code. It is kept for completeness. Do not build from it without first reconciling it with the project archive (Part 8).

```
### `Biko_Markets_OS_Full.md`

````markdown
# Biko Markets OS: Phase 0 + Phase 1 scaffold (single file)

Every file in the project, in order. Copy each section to the path in its heading.

## `.env.example`

```
VITE_GATEWAY_URL=http://localhost:8787
VITE_AUTH_AUTHORITY=https://auth.example.com
VITE_APP_ENV=development
VITE_FEATURE_TIER2_APPROVALS=false
VITE_FEATURE_SOCIAL_DRAFTS=false

# No secrets belong in the VITE_ block. Ads OAuth, HubSpot tokens and LLM keys live on the gateway.

# Bot only (bot/.env, never shipped to the browser)
# BOT_TOKEN=
# GATEWAY_URL=http://localhost:8787
# BOT_SERVICE_TOKEN=

```

## `README.md`

```markdown
# Biko Markets OS: Web & Telegram

The single internal operating system for Biko Markets. One gateway, one domain model, two clients:

- **Web app** (`src/`): depth. Strategy, finance, pipeline, reports, settings.
- **Telegram** (`bot/` + Mini App at `/tg/*`): presence. Approvals, alerts, quick lookups, time logging.

Full spec: `Biko_Markets_OS_Final_Handoff.md` (v1.1).

## Status: Phase 0 + Phase 1 scaffold

Included:

- Dual shell: `WebShell` (23 module routes, role-filtered nav) and `TelegramShell` (5 tabs under `/tg/*`).
- RBAC matrix per role per module (`src/app/roles.ts`), enforced in the UI mirror; the gateway remains authoritative.
- zod contracts for every entity in the spec (`src/shared/contracts/`); every gateway response is parsed.
- Single fetch wrapper (`src/shared/api/gateway.ts`) and TanStack Query hooks.
- MSW fixtures and handlers so the app runs with no backend.
- One notification spec rendered by three renderers (web toast, Telegram text, Mini App card).
- grammY bot with `/start`, `/pulse`, `/approvals`, `/help`, inline approve/reject/snooze, and force-reply rejection reasons. Phase 2+ commands answer with the phase they ship in.

Not yet built (Phase 1 feature folders and later): per-module UIs, SSE live sync, desktop/mobile component variants, the Pulse/Approvals/Queue/Clients/Me Mini App screens (currently stubs), and the T3 two-step confirm flow.

## Run it

```bash
npm install
cp .env.example .env
npm run dev          # http://localhost:5173 (MSW serves fixtures in dev)
npm run typecheck
npm run lint
npm test

cd bot && npm install && BOT_TOKEN=... npm start
```

Mini App: `http://localhost:5173/tg/pulse`.

## Open points

1. **Bot identity to the gateway.** The spec says the bot sends `X-Telegram-Init-Data`, but chat commands have no Mini App initData. The bot sends `X-Telegram-User-Id` plus a service bearer token; the gateway must resolve that through `LinkedSession`. Confirm this contract with the gateway team.
2. **Snooze type.** The bot snoozes `approval_t2` by default. Confirm the right notification type to snooze per recommendation.
3. **Shared contracts.** `bot/` imports `src/shared/contracts` directly. Move contracts to a workspace package before the bot ships separately.
4. **Auth.** `session.ts` uses a dev default role (`owner`). Replace with Biko SSO / Okta / Google before any real use.

```

## `bot/package.json`

```json
{
  "name": "biko-markets-bot",
  "private": true,
  "version": "1.1.0",
  "type": "module",
  "scripts": {
    "dev": "tsx watch src/index.ts",
    "start": "tsx src/index.ts",
    "typecheck": "tsc --noEmit"
  },
  "dependencies": {
    "grammy": "1.33.0",
    "zod": "3.23.8"
  },
  "devDependencies": {
    "tsx": "4.19.2",
    "typescript": "5.7.2",
    "@types/node": "22.10.2"
  }
}

```

## `bot/src/auth/initData.ts`

```ts
import { createHmac, timingSafeEqual } from 'node:crypto';

// Validates Telegram WebApp initData per Telegram's HMAC-SHA256 scheme.
// The gateway repeats this check on every request; the bot does it too for its own handlers.

export function validateInitData(initData: string, botToken: string, maxAgeSec = 86_400): boolean {
  const params = new URLSearchParams(initData);
  const hash = params.get('hash');
  if (!hash) return false;
  params.delete('hash');

  const dataCheckString = [...params.entries()]
    .sort(([a], [b]) => a.localeCompare(b))
    .map(([k, v]) => `${k}=${v}`)
    .join('\n');

  const secret = createHmac('sha256', 'WebAppData').update(botToken).digest();
  const expected = createHmac('sha256', secret).update(dataCheckString).digest('hex');

  const a = Buffer.from(hash, 'hex');
  const b = Buffer.from(expected, 'hex');
  if (a.length !== b.length || !timingSafeEqual(a, b)) return false;

  const authDate = Number(params.get('auth_date') ?? 0);
  return Date.now() / 1000 - authDate <= maxAgeSec;
}

```

## `bot/src/callbacks/index.ts`

```ts
import type { Bot } from 'grammy';
import { z } from 'zod';
import { botGateway } from '../gateway/client';

// Inline button handlers: approve:<id>, reject:<id>, snooze:<id>.
// Reject asks for a reason with force-reply; every rejection is logged gateway-side.

const pendingRejects = new Map<number, string>(); // chatId → recommendationId

const ok = z.object({ ok: z.literal(true) });

export function registerCallbacks(bot: Bot): void {
  bot.callbackQuery(/^approve:(.+)$/, async (ctx) => {
    const id = ctx.match[1] ?? '';
    await botGateway({
      method: 'POST',
      path: '/telegram/action',
      body: { kind: 'approve', recommendationId: id },
      telegramUserId: ctx.from.id,
      schema: ok,
    });
    await ctx.answerCallbackQuery({ text: 'Approved' });
    await ctx.editMessageReplyMarkup({ reply_markup: undefined });
  });

  bot.callbackQuery(/^reject:(.+)$/, async (ctx) => {
    const id = ctx.match[1] ?? '';
    const chatId = ctx.chat?.id;
    if (chatId !== undefined) pendingRejects.set(chatId, id);
    await ctx.answerCallbackQuery();
    await ctx.reply('Why are you rejecting this? Reply with a reason (at least 3 characters).', {
      reply_markup: { force_reply: true },
    });
  });

  bot.callbackQuery(/^snooze:(.+)$/, async (ctx) => {
    const until = new Date(Date.now() + 60 * 60 * 1000).toISOString();
    await botGateway({
      method: 'POST',
      path: '/telegram/action',
      body: { kind: 'snooze', type: 'approval_t2', until },
      telegramUserId: ctx.from.id,
      schema: ok,
    });
    await ctx.answerCallbackQuery({ text: 'Snoozed for 1 hour' });
  });

  // Captures the reason typed after a reject prompt.
  bot.on('message:text', async (ctx, next) => {
    const chatId = ctx.chat.id;
    const id = pendingRejects.get(chatId);
    if (!id) return next();
    const reason = ctx.message.text.trim();
    if (reason.length < 3) return ctx.reply('Reason must be at least 3 characters. Try again.');
    pendingRejects.delete(chatId);
    await botGateway({
      method: 'POST',
      path: '/telegram/action',
      body: { kind: 'reject', recommendationId: id, reason },
      telegramUserId: ctx.from.id,
      schema: ok,
    });
    return ctx.reply('Rejected and logged.');
  });
}

```

## `bot/src/commands/index.ts`

```ts
import type { Bot, Context } from 'grammy';
import { InlineKeyboard } from 'grammy';
import { z } from 'zod';
import { botGateway } from '../gateway/client';
import { Pulse, Recommendation, ListOf } from '../../../src/shared/contracts/index.js';
import { renderApprovalMessage } from '../notifications/approval.js';

// Phase 1 commands are live: /start, /pulse, /approvals, /help.
// Phase 2+ commands are registered so the surface is complete, but they answer with the
// phase they belong to rather than failing silently.

const PHASE_STUBS: Record<string, string> = {
  client: 'Phase 3',
  queue: 'Phase 1 (Mini App)',
  log: 'Phase 2',
  ar: 'Phase 2',
  kill: 'Phase 4 (2FA required)',
  pause: 'Phase 4',
  settings: 'Phase 3',
};

export function registerCommands(bot: Bot): void {
  bot.command('start', async (ctx) => {
    const token = ctx.match?.trim();
    if (token) {
      await botGateway({
        method: 'POST',
        path: '/telegram/link',
        body: { token },
        telegramUserId: ctx.from?.id ?? 0,
        schema: z.object({ ok: z.literal(true) }),
      });
      return ctx.reply('Telegram linked to your Biko Markets account.');
    }
    return ctx.reply('Welcome to Biko Markets OS. Link your account from Web Settings → Connect Telegram.');
  });

  bot.command('help', (ctx) =>
    ctx.reply(
      [
        '/pulse — today’s numbers',
        '/approvals — decisions waiting for you',
        '/help — this list',
      ].join('\n'),
    ),
  );

  bot.command('pulse', async (ctx) => {
    const p = await botGateway({
      path: '/telegram/pulse',
      telegramUserId: ctx.from?.id ?? 0,
      schema: Pulse,
    });
    return ctx.reply(
      [
        `Revenue (month): ${p.revenueMonth.toLocaleString()}`,
        `Utilization: ${p.utilizationPct}%`,
        `At-risk clients: ${p.atRiskClients}`,
        `Pending approvals: ${p.pendingApprovals}`,
      ].join('\n'),
    );
  });

  bot.command('approvals', async (ctx) => {
    const list = await botGateway({
      path: '/telegram/approvals',
      telegramUserId: ctx.from?.id ?? 0,
      schema: ListOf(Recommendation),
    });
    if (list.length === 0) return ctx.reply('Nothing waiting for approval.');
    for (const rec of list) {
      await sendApproval(ctx, rec);
    }
    return undefined;
  });

  for (const [cmd, phase] of Object.entries(PHASE_STUBS)) {
    bot.command(cmd, (ctx) => ctx.reply(`/${cmd} ships in ${phase}.`));
  }
}

async function sendApproval(ctx: Context, rec: z.infer<typeof Recommendation>): Promise<void> {
  const keyboard = new InlineKeyboard()
    .text('✅ Approve', `approve:${rec.id}`)
    .text('❌ Reject', `reject:${rec.id}`)
    .row()
    .url('📊 Details', `https://t.me/bikomarkets_bot/app?startapp=${rec.id}`)
    .text('⏸ Snooze 1h', `snooze:${rec.id}`);
  await ctx.reply(renderApprovalMessage(rec), { reply_markup: keyboard });
}

export { sendApproval };

```

## `bot/src/gateway/client.ts`

```ts
import { z } from 'zod';

// Bot → gateway client. The bot never holds platform secrets; it only forwards identity.
// Chat commands carry the linked Telegram user id plus the bot's service token. The gateway
// resolves that to a TeamMember via LinkedSession and applies the same RBAC as web.

const BASE_URL = process.env.GATEWAY_URL ?? 'http://localhost:8787';
const SERVICE_TOKEN = process.env.BOT_SERVICE_TOKEN ?? '';

export class BotGatewayError extends Error {
  constructor(readonly status: number, message: string) {
    super(message);
  }
}

interface CallOpts<T> {
  method?: 'GET' | 'POST';
  path: string;
  body?: unknown;
  telegramUserId: number;
  initData?: string;
  schema: z.ZodType<T>;
}

export async function botGateway<T>(opts: CallOpts<T>): Promise<T> {
  const headers: Record<string, string> = {
    Accept: 'application/json',
    Authorization: `Bearer ${SERVICE_TOKEN}`,
    'X-Telegram-User-Id': String(opts.telegramUserId),
    'X-Request-Id': crypto.randomUUID(),
  };
  if (opts.initData) headers['X-Telegram-Init-Data'] = opts.initData;
  if (opts.body !== undefined) headers['Content-Type'] = 'application/json';

  const res = await fetch(`${BASE_URL}${opts.path}`, {
    method: opts.method ?? 'GET',
    headers,
    body: opts.body === undefined ? undefined : JSON.stringify(opts.body),
  });
  const json: unknown = await res.json().catch(() => null);
  if (!res.ok) throw new BotGatewayError(res.status, `Gateway ${res.status} on ${opts.path}`);
  return opts.schema.parse(json);
}

```

## `bot/src/index.ts`

```ts
import { Bot } from 'grammy';
import { registerCommands } from './commands/index';
import { registerCallbacks } from './callbacks/index';

const token = process.env.BOT_TOKEN;
if (!token) throw new Error('BOT_TOKEN is required');

const bot = new Bot(token);

registerCommands(bot);
registerCallbacks(bot);

bot.catch((err) => {
  console.error('Bot error', err.error);
});

await bot.start({
  onStart: (me) => console.log(`@${me.username} is running`),
});

```

## `bot/src/notifications/approval.ts`

```ts
import type { z } from 'zod';
import type { Recommendation } from '../../../src/shared/contracts/index.js';

// Approval message format from the spec, rendered from the Recommendation contract.
export function renderApprovalMessage(rec: z.infer<typeof Recommendation>): string {
  const unit = rec.expectedImpact.unit === 'percent' ? '%' : '';
  const sign = rec.expectedImpact.delta >= 0 ? '+' : '';
  const impact = `${sign}${rec.expectedImpact.delta}${unit} ${rec.expectedImpact.metric}`;
  const cost = rec.cost !== undefined ? ` · Cost: $${rec.cost.toLocaleString()}/mo` : '';
  return [
    `🚨 Approval needed — ${rec.riskTier}`,
    `Client: ${rec.clientId ?? '—'} · Agent: ${rec.agent}`,
    `Action: ${rec.action}`,
    `Impact: ${impact}`,
    `Confidence: ${rec.confidence.toFixed(2)}${cost}`,
    `Rationale: ${rec.rationale}`,
  ].join('\n');
}

```

## `bot/tsconfig.json`

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "noEmit": true,
    "skipLibCheck": true,
    "types": ["node"]
  },
  "include": ["src", "../src/shared/contracts"]
}

```

## `eslint.config.js`

```javascript
import js from '@eslint/js';
import tseslint from 'typescript-eslint';

export default tseslint.config(
  { ignores: ['dist', 'bot'] },
  js.configs.recommended,
  ...tseslint.configs.recommendedTypeChecked,
  ...tseslint.configs.strictTypeChecked,
  {
    files: ['**/*.{ts,tsx}'],
    languageOptions: {
      parserOptions: {
        project: ['./tsconfig.json'],
        tsconfigRootDir: import.meta.dirname,
      },
    },
  },
);

```

## `index.html`

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Biko Markets OS</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>

```

## `package.json`

```json
{
  "name": "biko-markets-os",
  "private": true,
  "version": "1.1.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc --noEmit && vite build",
    "typecheck": "tsc --noEmit",
    "lint": "eslint .",
    "test": "vitest run"
  },
  "dependencies": {
    "@tanstack/react-query": "5.62.0",
    "react": "19.0.0",
    "react-dom": "19.0.0",
    "react-router-dom": "6.28.0",
    "zod": "3.23.8",
    "zustand": "5.0.2"
  },
  "devDependencies": {
    "@eslint/js": "9.17.0",
    "@playwright/test": "1.49.1",
    "@testing-library/react": "16.1.0",
    "@types/react": "19.0.1",
    "@types/react-dom": "19.0.1",
    "@vitejs/plugin-react": "4.3.4",
    "eslint": "9.17.0",
    "msw": "2.6.8",
    "typescript": "5.7.2",
    "typescript-eslint": "8.18.0",
    "vite": "6.0.5",
    "vitest": "2.1.8"
  }
}

```

## `src/app/ModulePage.tsx`

```tsx
import { canRead, canWrite, type Module } from './roles';
import { useSession } from './session';
import { usePulse } from '../shared/api/queries';

// Stub page for each module. Real module UIs land in their phase; this proves the
// route, the RBAC gate and a live data read.

export function ModulePage({ module, title }: { module: Module; title: string }) {
  const role = useSession((s) => s.role);
  const pulse = usePulse();

  if (!canRead(role, module)) {
    return (
      <section>
        <h1>{title}</h1>
        <p>Your role does not have access to this module.</p>
      </section>
    );
  }

  return (
    <section>
      <h1>{title}</h1>
      <p>
        Access: {canWrite(role, module) ? 'read + write' : 'read only'} · role: {role}
      </p>
      {module === 'command' && (
        <dl>
          <dt>Revenue (month)</dt>
          <dd>{pulse.data ? pulse.data.revenueMonth.toLocaleString() : '…'}</dd>
          <dt>Utilization</dt>
          <dd>{pulse.data ? `${pulse.data.utilizationPct}%` : '…'}</dd>
          <dt>At-risk clients</dt>
          <dd>{pulse.data?.atRiskClients ?? '…'}</dd>
          <dt>Pending approvals</dt>
          <dd>{pulse.data?.pendingApprovals ?? '…'}</dd>
        </dl>
      )}
    </section>
  );
}

```

## `src/app/layouts/TelegramShell.tsx`

```tsx
import { useEffect } from 'react';
import { NavLink, Outlet } from 'react-router-dom';
import { applyTelegramTheme, expandWebApp, getWebApp } from '../telegram/WebAppProvider';

// Mobile shell for the Telegram Mini App: five bottom-nav tabs.
const TABS = [
  { to: 'pulse', label: 'Pulse' },
  { to: 'approvals', label: 'Approvals' },
  { to: 'queue', label: 'Queue' },
  { to: 'clients', label: 'Clients' },
  { to: 'me', label: 'Me' },
] as const;

export function TelegramShell() {
  useEffect(() => {
    expandWebApp();
    applyTelegramTheme();
    getWebApp()?.BackButton.onClick(() => window.history.back());
  }, []);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', minHeight: '100dvh' }}>
      <main style={{ flex: 1, padding: 16, overflowX: 'hidden' }}>
        <Outlet />
      </main>
      <nav
        aria-label="Mini App tabs"
        style={{ display: 'grid', gridTemplateColumns: 'repeat(5, 1fr)', borderTop: '1px solid #8883' }}
      >
        {TABS.map((t) => (
          <NavLink key={t.to} to={t.to} style={{ textAlign: 'center', padding: 12 }}>
            {t.label}
          </NavLink>
        ))}
      </nav>
    </div>
  );
}

```

## `src/app/layouts/WebShell.tsx`

```tsx
import { NavLink, Outlet } from 'react-router-dom';
import { canRead, MODULES, type Module } from '../roles';
import { useSession } from '../session';

const LABELS: Record<Module, string> = {
  command: 'Command Center',
  clients: 'Clients',
  clientDetail: 'Client detail',
  engagements: 'Engagements',
  work: 'Work',
  campaigns: 'Campaigns',
  experiments: 'Experiments',
  agents: 'Agents',
  recommendations: 'Recommendations',
  approvals: 'Approvals',
  reports: 'Reports',
  pipeline: 'Pipeline',
  people: 'People',
  time: 'Time',
  billing: 'Billing',
  finance: 'Finance',
  knowledge: 'Knowledge',
  integrations: 'Integrations',
  guardrails: 'Guardrails',
  audit: 'Audit',
  decisions: 'Decisions',
  evals: 'Evals',
  settings: 'Settings',
};

const PATHS: Record<Module, string> = {
  command: '/',
  clients: '/clients',
  clientDetail: '/clients/dev-client',
  engagements: '/engagements',
  work: '/work',
  campaigns: '/campaigns',
  experiments: '/experiments',
  agents: '/agents',
  recommendations: '/recommendations',
  approvals: '/approvals',
  reports: '/reports',
  pipeline: '/pipeline',
  people: '/people',
  time: '/time',
  billing: '/billing',
  finance: '/finance',
  knowledge: '/knowledge',
  integrations: '/integrations',
  guardrails: '/guardrails',
  audit: '/audit',
  decisions: '/decisions',
  evals: '/evals',
  settings: '/settings',
};

export function WebShell() {
  const role = useSession((s) => s.role);
  const visible = MODULES.filter((m) => canRead(role, m) && m !== 'clientDetail');

  return (
    <div style={{ display: 'grid', gridTemplateColumns: '220px 1fr', minHeight: '100vh' }}>
      <nav aria-label="Modules" style={{ padding: 16, borderRight: '1px solid #8883' }}>
        <strong>Biko Markets OS</strong>
        <ul style={{ listStyle: 'none', padding: 0, marginTop: 12 }}>
          {visible.map((m) => (
            <li key={m}>
              <NavLink to={PATHS[m]} end={m === 'command'}>
                {LABELS[m]}
              </NavLink>
            </li>
          ))}
        </ul>
      </nav>
      <main style={{ padding: 24 }}>
        <Outlet />
      </main>
    </div>
  );
}

```

## `src/app/providers.tsx`

```tsx
import { Component, type ReactNode, useEffect, useState } from 'react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';

// QueryClient, Theme, Auth, ErrorBoundary. Auth is a session store today.

class ErrorBoundary extends Component<{ children: ReactNode }, { error: Error | null }> {
  state: { error: Error | null } = { error: null };

  static getDerivedStateFromError(error: Error) {
    return { error };
  }

  render() {
    if (this.state.error) {
      return (
        <div role="alert" style={{ padding: 24 }}>
          <h1>Something went wrong</h1>
          <p>{this.state.error.message}</p>
        </div>
      );
    }
    return this.props.children;
  }
}

function ThemeSync({ children }: { children: ReactNode }) {
  // Follows the system colour scheme; the Telegram shell overrides with themeParams.
  const [scheme, setScheme] = useState<'light' | 'dark'>(() =>
    window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light',
  );
  useEffect(() => {
    const mq = window.matchMedia('(prefers-color-scheme: dark)');
    const onChange = (e: MediaQueryListEvent) => setScheme(e.matches ? 'dark' : 'light');
    mq.addEventListener('change', onChange);
    return () => mq.removeEventListener('change', onChange);
  }, []);
  useEffect(() => {
    document.documentElement.dataset.theme = scheme;
  }, [scheme]);
  return <>{children}</>;
}

export function Providers({ children }: { children: ReactNode }) {
  const [client] = useState(
    () =>
      new QueryClient({
        defaultOptions: { queries: { staleTime: 15_000, refetchOnWindowFocus: false } },
      }),
  );
  return (
    <ErrorBoundary>
      <QueryClientProvider client={client}>
        <ThemeSync>{children}</ThemeSync>
      </QueryClientProvider>
    </ErrorBoundary>
  );
}

```

## `src/app/roles.ts`

```ts
// RBAC matrix: per role, per module. Enforced at the gateway; mirrored here so the UI
// hides what a role cannot reach. Per-client scope is enforced at the gateway only.

export const ROLES = [
  'owner',
  'am',
  'strategist',
  'specialist',
  'designer',
  'finance',
  'freelancer',
  'client',
] as const;
export type Role = (typeof ROLES)[number];

export const MODULES = [
  'command',
  'clients',
  'clientDetail',
  'engagements',
  'work',
  'campaigns',
  'experiments',
  'agents',
  'recommendations',
  'approvals',
  'reports',
  'pipeline',
  'people',
  'time',
  'billing',
  'finance',
  'knowledge',
  'integrations',
  'guardrails',
  'audit',
  'decisions',
  'evals',
  'settings',
] as const;
export type Module = (typeof MODULES)[number];

export type Access = 'none' | 'read' | 'write';

type Matrix = Record<Role, Partial<Record<Module, Access>>>;

export const RBAC: Matrix = {
  owner: Object.fromEntries(MODULES.map((m) => [m, 'write'])) as Record<Module, Access>,
  am: {
    command: 'read',
    clients: 'read',
    clientDetail: 'write',
    engagements: 'read',
    work: 'read',
    campaigns: 'read',
    experiments: 'read',
    agents: 'read',
    recommendations: 'read',
    approvals: 'write',
    reports: 'write',
    pipeline: 'read',
    people: 'read',
    time: 'read',
    billing: 'read',
    finance: 'read',
    knowledge: 'read',
    integrations: 'read',
    guardrails: 'read',
    audit: 'read',
    decisions: 'read',
    evals: 'read',
  },
  strategist: {
    command: 'read',
    clients: 'read',
    clientDetail: 'read',
    work: 'read',
    campaigns: 'write',
    experiments: 'write',
    recommendations: 'read',
    approvals: 'write',
    reports: 'write',
    knowledge: 'read',
    decisions: 'write',
    evals: 'read',
  },
  specialist: {
    command: 'read',
    clientDetail: 'read',
    work: 'write',
    campaigns: 'read',
    experiments: 'read',
    agents: 'read',
    recommendations: 'read',
    approvals: 'write',
    time: 'write',
    knowledge: 'read',
  },
  designer: {
    command: 'read',
    clientDetail: 'read',
    work: 'write',
    approvals: 'read',
    knowledge: 'read',
  },
  finance: {
    command: 'read',
    clients: 'read',
    engagements: 'read',
    time: 'read',
    billing: 'write',
    finance: 'write',
    audit: 'read',
  },
  freelancer: {
    command: 'read',
    work: 'write',
    time: 'write',
  },
  client: {
    clientDetail: 'read',
    reports: 'read',
    approvals: 'write',
  },
};

export function accessFor(role: Role, module: Module): Access {
  return RBAC[role][module] ?? 'none';
}

export function canRead(role: Role, module: Module): boolean {
  return accessFor(role, module) !== 'none';
}

export function canWrite(role: Role, module: Module): boolean {
  return accessFor(role, module) === 'write';
}

```

## `src/app/router.tsx`

```tsx
import { createBrowserRouter, Navigate, RouterProvider, type RouteObject } from 'react-router-dom';
import { WebShell } from './layouts/WebShell';
import { TelegramShell } from './layouts/TelegramShell';
import { ModulePage } from './ModulePage';
import { MODULES, type Module } from './roles';

// 23 web modules, each stubbed as ModulePage until its phase lands.
const WEB_ROUTES: Record<Module, { path: string; title: string }> = {
  command: { path: '/', title: 'Command Center' },
  clients: { path: '/clients', title: 'Clients' },
  clientDetail: { path: '/clients/:id', title: 'Client detail' },
  engagements: { path: '/engagements', title: 'Engagements' },
  work: { path: '/work', title: 'Work' },
  campaigns: { path: '/campaigns', title: 'Campaigns' },
  experiments: { path: '/experiments', title: 'Experiments' },
  agents: { path: '/agents', title: 'Agents' },
  recommendations: { path: '/recommendations', title: 'Recommendations' },
  approvals: { path: '/approvals', title: 'Approvals' },
  reports: { path: '/reports', title: 'Reports' },
  pipeline: { path: '/pipeline', title: 'Pipeline' },
  people: { path: '/people', title: 'People' },
  time: { path: '/time', title: 'Time' },
  billing: { path: '/billing', title: 'Billing' },
  finance: { path: '/finance', title: 'Finance' },
  knowledge: { path: '/knowledge', title: 'Knowledge' },
  integrations: { path: '/integrations', title: 'Integrations' },
  guardrails: { path: '/guardrails', title: 'Guardrails' },
  audit: { path: '/audit', title: 'Audit' },
  decisions: { path: '/decisions', title: 'Decisions' },
  evals: { path: '/evals', title: 'Evals' },
  settings: { path: '/settings', title: 'Settings' },
};

const webChildren: RouteObject[] = MODULES.map((m) => ({
  path: WEB_ROUTES[m].path,
  element: <ModulePage module={m} title={WEB_ROUTES[m].title} />,
}));

// Mini App: five bottom-nav tabs, served under /tg/*.
const TG_TABS = ['pulse', 'approvals', 'queue', 'clients', 'me'] as const;

const tgChildren: RouteObject[] = [
  { index: true, element: <Navigate to="pulse" replace /> },
  ...TG_TABS.map((tab) => ({
    path: tab,
    element: <ModulePage module="command" title={`Mini App · ${tab}`} />,
  })),
];

const router = createBrowserRouter([
  {
    path: '/',
    element: <WebShell />,
    children: webChildren,
  },
  {
    path: '/tg',
    element: <TelegramShell />,
    children: tgChildren,
  },
]);

export function AppRouter() {
  return <RouterProvider router={router} />;
}

```

## `src/app/session.ts`

```ts
import { create } from 'zustand';
import type { Role } from './roles';

// Session state. Real auth (Biko SSO / Okta / Google) replaces the dev defaults in Phase 1.

interface SessionState {
  userId: string;
  role: Role;
  token: string | null;
  setSession: (s: { userId: string; role: Role; token: string | null }) => void;
}

export const useSession = create<SessionState>((set) => ({
  userId: 'dev-user',
  role: 'owner',
  token: null,
  setSession: (s) => set(s),
}));

```

## `src/app/telegram/WebAppProvider.ts`

```ts
// Thin wrapper over window.Telegram.WebApp. Every call is a no-op outside Telegram,
// so the Mini App route still renders in a normal browser during development.

export interface TgWebApp {
  initData: string;
  themeParams: Record<string, string>;
  colorScheme: 'light' | 'dark';
  expand: () => void;
  ready: () => void;
  BackButton: { onClick: (cb: () => void) => void; show: () => void; hide: () => void };
  HapticFeedback: { impactOccurred: (style: 'light' | 'medium' | 'heavy') => void };
  showConfirm: (message: string, cb: (ok: boolean) => void) => void;
}

declare global {
  interface Window {
    Telegram?: { WebApp?: TgWebApp };
  }
}

export function getWebApp(): TgWebApp | undefined {
  return window.Telegram?.WebApp;
}

export function expandWebApp(): void {
  const app = getWebApp();
  app?.ready();
  app?.expand();
}

// Maps Telegram themeParams onto CSS custom properties used by the design tokens.
export function applyTelegramTheme(): void {
  const app = getWebApp();
  if (!app) return;
  const root = document.documentElement;
  for (const [key, value] of Object.entries(app.themeParams)) {
    root.style.setProperty(`--tg-${key.replace(/_/g, '-')}`, value);
  }
  root.dataset.theme = app.colorScheme;
}

```

## `src/main.tsx`

```tsx
import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { Providers } from './app/providers';
import { AppRouter } from './app/router';

async function bootstrap() {
  // Mock Service Worker serves fixtures in development. Run `npx msw init public --save` once.
  if (import.meta.env.DEV) {
    const { worker } = await import('./mocks/browser');
    await worker.start({ onUnhandledRequest: 'bypass' });
  }

  const root = document.getElementById('root');
  if (!root) throw new Error('Missing #root element');

  createRoot(root).render(
    <StrictMode>
      <Providers>
        <AppRouter />
      </Providers>
    </StrictMode>,
  );
}

void bootstrap();

```

## `src/mocks/browser.ts`

```ts
import { setupWorker } from 'msw/browser';
import { handlers } from './handlers';

export const worker = setupWorker(...handlers);

```

## `src/mocks/fixtures.ts`

```ts
// MSW fixtures. Shapes match src/shared/contracts exactly; handlers parse nothing,
// but the gateway client does, so a drifting fixture fails the app loudly in dev.

export const clients = [
  {
    id: 'acme-co',
    name: 'Acme Co',
    industry: 'Retail',
    status: 'active',
    brandKitId: 'bk-acme',
    healthScore: 82,
    ownerId: 'dev-user',
    retainer: 6500,
  },
  {
    id: 'northwind',
    name: 'Northwind Health',
    industry: 'Healthcare',
    status: 'active',
    brandKitId: 'bk-northwind',
    healthScore: 58,
    ownerId: 'dev-user',
    retainer: 9000,
  },
  {
    id: 'lumen-labs',
    name: 'Lumen Labs',
    industry: 'SaaS',
    status: 'prospect',
    brandKitId: 'bk-lumen',
    healthScore: 0,
    ownerId: 'dev-user',
  },
] as const;

export const engagements = [
  {
    id: 'eng-acme-1',
    clientId: 'acme-co',
    scope: 'Paid + lifecycle retainer',
    hoursAllocated: 60,
    hoursBurned: 48,
    monthlyFee: 6500,
    start: '2026-01-01T00:00:00.000Z',
  },
  {
    id: 'eng-northwind-1',
    clientId: 'northwind',
    scope: 'SEO + content retainer',
    hoursAllocated: 80,
    hoursBurned: 91,
    monthlyFee: 9000,
    start: '2026-03-01T00:00:00.000Z',
  },
] as const;

export const recommendations = [
  {
    id: 'rec_123',
    agent: 'paid',
    clientId: 'acme-co',
    title: 'Raise Google Ads daily budget',
    action: 'Raise Google Ads daily budget $400 → $550',
    rationale: 'CTR 3.1% (vs 1.9% target), 14d conv rate +22%.',
    expectedImpact: { metric: 'conversions', delta: 18, unit: 'percent' },
    cost: 4500,
    confidence: 0.78,
    riskTier: 'T2',
    requiresApproval: true,
    status: 'proposed',
    createdAt: '2026-12-02T08:00:00.000Z',
  },
  {
    id: 'rec_124',
    agent: 'seo',
    clientId: 'northwind',
    title: 'Fix 12 broken internal links',
    action: 'Publish redirect map for 12 broken internal links',
    rationale: 'Crawl found 12 4xx internal links on high-traffic pages.',
    expectedImpact: { metric: 'crawl_errors', delta: -12, unit: 'count' },
    confidence: 0.94,
    riskTier: 'T1',
    requiresApproval: false,
    status: 'proposed',
    createdAt: '2026-12-02T09:30:00.000Z',
  },
  {
    id: 'rec_125',
    agent: 'paid',
    clientId: 'acme-co',
    title: 'Shift $2,000 from Meta to Google',
    action: 'Move $2,000 monthly budget from Meta Ads to Google Ads',
    rationale: 'Google CPA 22% lower over 30 days.',
    expectedImpact: { metric: 'cpa', delta: -22, unit: 'percent' },
    confidence: 0.61,
    riskTier: 'T3',
    requiresApproval: true,
    status: 'proposed',
    createdAt: '2026-12-02T10:15:00.000Z',
  },
] as const;

export const pulse = {
  revenueMonth: 46500,
  utilizationPct: 74,
  atRiskClients: 1,
  pendingApprovals: 2,
} as const;

export const work = [
  { id: 'work-1', title: 'Q1 landing page refresh', clientId: 'acme-co', status: 'in_progress', dueAt: '2026-12-10T00:00:00.000Z' },
  { id: 'work-2', title: 'Monthly SEO audit', clientId: 'northwind', status: 'todo', dueAt: '2026-12-05T00:00:00.000Z' },
] as const;

```

## `src/mocks/handlers.ts`

```ts
import { http, HttpResponse } from 'msw';
import { clients, engagements, pulse, recommendations, work } from './fixtures';

const BASE = import.meta.env.VITE_GATEWAY_URL ?? 'http://localhost:8787';

export const handlers = [
  http.get(`${BASE}/pulse`, () => HttpResponse.json(pulse)),
  http.get(`${BASE}/clients`, () => HttpResponse.json(clients)),
  http.get(`${BASE}/clients/:id`, ({ params }) => {
    const found = clients.find((c) => c.id === params.id);
    return found ? HttpResponse.json(found) : HttpResponse.json({ error: 'not_found' }, { status: 404 });
  }),
  http.get(`${BASE}/engagements`, () => HttpResponse.json(engagements)),
  http.get(`${BASE}/work`, () => HttpResponse.json(work)),
  http.get(`${BASE}/recommendations`, ({ request }) => {
    const url = new URL(request.url);
    const status = url.searchParams.get('status');
    const riskTier = url.searchParams.get('riskTier');
    const clientId = url.searchParams.get('clientId');
    const list = recommendations.filter(
      (r) =>
        (!status || r.status === status) &&
        (!riskTier || r.riskTier === riskTier) &&
        (!clientId || r.clientId === clientId),
    );
    return HttpResponse.json(list);
  }),
  http.post(`${BASE}/recommendations/:id/approve`, () => HttpResponse.json({ ok: true })),
  http.post(`${BASE}/recommendations/:id/reject`, () => HttpResponse.json({ ok: true })),
  http.get(`${BASE}/telegram/pulse`, () => HttpResponse.json(pulse)),
  http.get(`${BASE}/telegram/approvals`, () =>
    HttpResponse.json(recommendations.filter((r) => r.requiresApproval)),
  ),
];

```

## `src/shared/api/gateway.ts`

```ts
import type { ZodType } from 'zod';

// The only file in the web app that calls fetch. Every hook goes through gatewayRequest.
// Auth, retries, tracing and the MSW swap all live here.

const BASE_URL = import.meta.env.VITE_GATEWAY_URL ?? 'http://localhost:8787';

export class GatewayError extends Error {
  constructor(
    message: string,
    readonly status: number,
    readonly body: unknown,
  ) {
    super(message);
    this.name = 'GatewayError';
  }
}

export interface GatewayRequest<T> {
  method?: 'GET' | 'POST' | 'PATCH';
  path: string;
  body?: unknown;
  schema: ZodType<T>;
  token?: string | null;
  initData?: string;
  retries?: number;
}

function requestId(): string {
  return crypto.randomUUID();
}

export async function gatewayRequest<T>(req: GatewayRequest<T>): Promise<T> {
  const method = req.method ?? 'GET';
  const retries = req.retries ?? (method === 'GET' ? 1 : 0);
  const headers: Record<string, string> = {
    Accept: 'application/json',
    'X-Request-Id': requestId(),
  };
  if (req.body !== undefined) headers['Content-Type'] = 'application/json';
  if (req.token) headers.Authorization = `Bearer ${req.token}`;
  if (req.initData) headers['X-Telegram-Init-Data'] = req.initData;

  let lastError: unknown;
  for (let attempt = 0; attempt <= retries; attempt += 1) {
    try {
      const res = await fetch(`${BASE_URL}${req.path}`, {
        method,
        headers,
        body: req.body === undefined ? undefined : JSON.stringify(req.body),
      });
      const json: unknown = await res.json().catch(() => null);
      if (!res.ok) {
        if (res.status >= 500 && attempt < retries) continue;
        throw new GatewayError(`Gateway ${res.status} on ${req.path}`, res.status, json);
      }
      // Every response is parsed against its contract. Shape drift fails loudly.
      return req.schema.parse(json);
    } catch (err) {
      lastError = err;
      if (err instanceof GatewayError) throw err;
    }
  }
  throw lastError;
}

```

## `src/shared/api/queries.ts`

```ts
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { z } from 'zod';
import {
  Client,
  Engagement,
  ListOf,
  Pulse,
  Recommendation,
  type ApprovalDecision,
} from '../contracts';
import { gatewayRequest } from './gateway';
import { useSession } from '../../app/session';

// TanStack Query hooks. Each one goes through gatewayRequest and is validated by zod.

function useToken(): string | null {
  return useSession((s) => s.token);
}

export function usePulse() {
  const token = useToken();
  return useQuery({
    queryKey: ['pulse'],
    queryFn: () => gatewayRequest({ path: '/pulse', schema: Pulse, token }),
  });
}

export function useClients() {
  const token = useToken();
  return useQuery({
    queryKey: ['clients'],
    queryFn: () => gatewayRequest({ path: '/clients', schema: ListOf(Client), token }),
  });
}

export function useClient(id: string) {
  const token = useToken();
  return useQuery({
    queryKey: ['clients', id],
    queryFn: () => gatewayRequest({ path: `/clients/${id}`, schema: Client, token }),
    enabled: id.length > 0,
  });
}

export function useEngagements() {
  const token = useToken();
  return useQuery({
    queryKey: ['engagements'],
    queryFn: () => gatewayRequest({ path: '/engagements', schema: ListOf(Engagement), token }),
  });
}

export function useRecommendations(params: { status?: string; riskTier?: string } = {}) {
  const token = useToken();
  const qs = new URLSearchParams(
    Object.entries(params).filter((e): e is [string, string] => typeof e[1] === 'string'),
  ).toString();
  return useQuery({
    queryKey: ['recommendations', params],
    queryFn: () =>
      gatewayRequest({
        path: `/recommendations${qs ? `?${qs}` : ''}`,
        schema: ListOf(Recommendation),
        token,
      }),
  });
}

export function useDecide() {
  const token = useToken();
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (decision: ApprovalDecision) => {
      const action = decision.decision === 'approve' ? 'approve' : 'reject';
      return gatewayRequest({
        method: 'POST',
        path: `/recommendations/${decision.recommendationId}/${action}`,
        body: decision,
        schema: z.object({ ok: z.literal(true) }),
        token,
      });
    },
    onSuccess: () => qc.invalidateQueries({ queryKey: ['recommendations'] }),
  });
}

```

## `src/shared/api/telegram.ts`

```ts
import { z } from 'zod';
import { BotAction, ListOf, Pulse, Recommendation } from '../contracts';
import { gatewayRequest } from './gateway';

// /telegram/* endpoints used by the Mini App. Same RBAC as web; initData is validated gateway-side.

export function getTelegramPulse(initData: string) {
  return gatewayRequest({ path: '/telegram/pulse', schema: Pulse, initData });
}

export function getTelegramApprovals(initData: string) {
  return gatewayRequest({ path: '/telegram/approvals', schema: ListOf(Recommendation), initData });
}

export function postTelegramAction(initData: string, action: BotAction) {
  return gatewayRequest({
    method: 'POST',
    path: '/telegram/action',
    body: BotAction.parse(action),
    schema: z.object({ ok: z.literal(true) }),
    initData,
  });
}

```

## `src/shared/contracts/index.ts`

```ts
import { z } from 'zod';

export const Agent = z.enum(['analytics', 'seo', 'content', 'paid', 'lifecycle', 'social', 'ops']);
export type Agent = z.infer<typeof Agent>;

export const RiskTier = z.enum(['T0', 'T1', 'T2', 'T3', 'T4']);
export type RiskTier = z.infer<typeof RiskTier>;

export const Surface = z.enum(['web', 'telegram_bot', 'telegram_mini_app']);
export type Surface = z.infer<typeof Surface>;

export const Client = z.object({
  id: z.string(),
  name: z.string(),
  industry: z.string().optional(),
  status: z.enum(['active', 'paused', 'churned', 'prospect']),
  brandKitId: z.string(),
  healthScore: z.number().min(0).max(100),
  ownerId: z.string(),
  retainer: z.number().optional(),
});
export type Client = z.infer<typeof Client>;

export const Engagement = z.object({
  id: z.string(),
  clientId: z.string(),
  scope: z.string(),
  hoursAllocated: z.number(),
  hoursBurned: z.number(),
  monthlyFee: z.number(),
  start: z.string().datetime(),
  end: z.string().datetime().optional(),
});
export type Engagement = z.infer<typeof Engagement>;

export const Recommendation = z.object({
  id: z.string(),
  agent: Agent,
  clientId: z.string().optional(),
  title: z.string(),
  action: z.string(),
  rationale: z.string(),
  expectedImpact: z.object({
    metric: z.string(),
    delta: z.number(),
    unit: z.string(),
  }),
  cost: z.number().optional(),
  confidence: z.number().min(0).max(1),
  riskTier: RiskTier,
  requiresApproval: z.boolean(),
  status: z.enum(['proposed', 'approved', 'rejected', 'executed', 'failed']),
  createdAt: z.string().datetime(),
});
export type Recommendation = z.infer<typeof Recommendation>;

// Reason is required for reject, optional for approve.
export const ApprovalDecision = z.discriminatedUnion('decision', [
  z.object({
    recommendationId: z.string(),
    decision: z.literal('approve'),
    reason: z.string().min(3).optional(),
    actorId: z.string(),
    surface: Surface,
  }),
  z.object({
    recommendationId: z.string(),
    decision: z.literal('reject'),
    reason: z.string().min(3),
    actorId: z.string(),
    surface: Surface,
  }),
]);
export type ApprovalDecision = z.infer<typeof ApprovalDecision>;

export const LinkedSession = z.object({
  id: z.string(),
  userId: z.string(),
  telegramId: z.string(),
  telegramUsername: z.string().optional(),
  linkedAt: z.string().datetime(),
  lastSeenAt: z.string().datetime(),
});
export type LinkedSession = z.infer<typeof LinkedSession>;

export const NotificationType = z.enum([
  'anomaly',
  'approval_t1',
  'approval_t2',
  'approval_t3',
  'mention',
  'deadline',
  'invoice_paid',
  'client_at_risk',
  'kill_switch',
  'weekly_digest',
]);
export type NotificationType = z.infer<typeof NotificationType>;

export const NotificationPref = z.object({
  userId: z.string(),
  type: NotificationType,
  channel: z.enum(['web', 'telegram', 'both', 'none']),
  loudness: z.enum(['silent', 'normal', 'loud']),
});
export type NotificationPref = z.infer<typeof NotificationPref>;

export const BotAction = z.discriminatedUnion('kind', [
  z.object({
    kind: z.literal('approve'),
    recommendationId: z.string(),
    reason: z.string().optional(),
  }),
  z.object({
    kind: z.literal('reject'),
    recommendationId: z.string(),
    reason: z.string().min(3),
  }),
  z.object({
    kind: z.literal('snooze'),
    type: z.string(),
    until: z.string().datetime(),
  }),
  z.object({
    kind: z.literal('log_time'),
    clientId: z.string(),
    hours: z.number().positive(),
    activity: z.string(),
  }),
]);
export type BotAction = z.infer<typeof BotAction>;

export const Pulse = z.object({
  revenueMonth: z.number(),
  utilizationPct: z.number().min(0).max(100),
  atRiskClients: z.number().int().nonnegative(),
  pendingApprovals: z.number().int().nonnegative(),
});
export type Pulse = z.infer<typeof Pulse>;

export const ListOf = <T extends z.ZodTypeAny>(item: T) => z.array(item);

export const Work = z.object({
  id: z.string(),
  title: z.string(),
  clientId: z.string(),
  status: z.enum(['todo', 'in_progress', 'review', 'done']),
  dueAt: z.string().datetime(),
});
export type Work = z.infer<typeof Work>;

```

## `src/shared/notifications/templates.ts`

```ts
import type { NotificationType } from '../contracts';

// One spec per notification type. Three renderers (web toast, Telegram message,
// Mini App card) read the same spec, so the wording cannot drift between channels.

export type Loudness = 'silent' | 'normal' | 'loud';

export interface NotificationSpec {
  type: NotificationType;
  title: string;
  bodyLines: [string?, string?, string?];
  fields: { label: string; value: string }[];
  actions: ('approve' | 'reject' | 'details' | 'snooze')[];
  deepLink: string;
  loudness: Loudness;
}

export interface TemplateInput {
  title: string;
  lines: string[];
  fields?: { label: string; value: string }[];
  recommendationId?: string;
}

const CONFIG: Record<
  NotificationType,
  { loudness: Loudness; actions: NotificationSpec['actions']; path: (id?: string) => string }
> = {
  anomaly: { loudness: 'silent', actions: ['details'], path: () => '/audit' },
  approval_t1: { loudness: 'normal', actions: ['approve', 'reject', 'details'], path: (id) => `/recommendations/${id ?? ''}` },
  approval_t2: { loudness: 'normal', actions: ['approve', 'reject', 'details', 'snooze'], path: (id) => `/recommendations/${id ?? ''}` },
  approval_t3: { loudness: 'loud', actions: ['approve', 'reject', 'details'], path: (id) => `/approvals?focus=${id ?? ''}` },
  mention: { loudness: 'normal', actions: ['details'], path: () => '/' },
  deadline: { loudness: 'normal', actions: ['details', 'snooze'], path: () => '/work' },
  invoice_paid: { loudness: 'silent', actions: ['details'], path: () => '/billing' },
  client_at_risk: { loudness: 'loud', actions: ['details'], path: () => '/clients' },
  kill_switch: { loudness: 'loud', actions: ['details'], path: () => '/guardrails' },
  weekly_digest: { loudness: 'silent', actions: ['details'], path: () => '/' },
};

export function buildSpec(type: NotificationType, input: TemplateInput): NotificationSpec {
  const cfg = CONFIG[type];
  const [a, b, c] = input.lines.slice(0, 3);
  return {
    type,
    title: input.title,
    bodyLines: [a, b, c],
    fields: input.fields ?? [],
    actions: cfg.actions,
    deepLink: `https://bikomarkets.com${cfg.path(input.recommendationId)}?surface=tg`,
    loudness: cfg.loudness,
  };
}

// Renderer 1: web toast
export function renderWebToast(spec: NotificationSpec): { title: string; body: string } {
  return {
    title: spec.title,
    body: spec.bodyLines.filter(Boolean).join(' · '),
  };
}

// Renderer 2: Telegram message (plain text; the bot attaches inline keyboards from `actions`)
export function renderTelegramText(spec: NotificationSpec): string {
  const lines = [spec.title, ...spec.bodyLines.filter((l): l is string => Boolean(l))];
  for (const f of spec.fields) lines.push(`${f.label}: ${f.value}`);
  return lines.join('\n');
}

// Renderer 3: Mini App card
export function renderMiniAppCard(spec: NotificationSpec): {
  heading: string;
  lines: string[];
  fields: { label: string; value: string }[];
  actions: NotificationSpec['actions'];
  openOnWeb: string;
} {
  return {
    heading: spec.title,
    lines: spec.bodyLines.filter((l): l is string => Boolean(l)),
    fields: spec.fields,
    actions: spec.actions,
    openOnWeb: spec.deepLink,
  };
}

```

## `tsconfig.json`

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": ["ES2023", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "moduleResolution": "bundler",
    "jsx": "react-jsx",
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "noEmit": true,
    "isolatedModules": true,
    "skipLibCheck": true,
    "types": ["vite/client"]
  },
  "include": ["src"]
}

```

## `vite.config.ts`

```ts
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  server: { port: 5173 },
});

```

````

```

---

# Part 8. Phase 0 audit of your project (verbatim)

```
### `PHASE0_AUDIT.md`

````markdown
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
````

```

---

# Part 9. Complete specification (verbatim)

```
### `BIKO_COMPLETE_SPEC.md`

````markdown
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
````

```

---

# Part 10. Project configuration and documentation files (verbatim)

Each file is shown in full, with its path in the project archive.

### `README.md`

````markdown
# React + TypeScript + Vite

This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Babel](https://babeljs.io/) (or [oxc](https://oxc.rs) when used in [rolldown-vite](https://vite.dev/guide/rolldown)) for Fast Refresh
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/) for Fast Refresh

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the ESLint configuration

If you are developing a production application, we recommend updating the configuration to enable type-aware lint rules:

```js
export default defineConfig([
  globalIgnores(['dist']),
  {
    files: ['**/*.{ts,tsx}'],
    extends: [
      // Other configs...

      // Remove tseslint.configs.recommended and replace with this
      tseslint.configs.recommendedTypeChecked,
      // Alternatively, use this for stricter rules
      tseslint.configs.strictTypeChecked,
      // Optionally, add this for stylistic rules
      tseslint.configs.stylisticTypeChecked,

      // Other configs...
    ],
    languageOptions: {
      parserOptions: {
        project: ['./tsconfig.node.json', './tsconfig.app.json'],
        tsconfigRootDir: import.meta.dirname,
      },
      // other options...
    },
  },
])
```

You can also install [eslint-plugin-react-x](https://github.com/Rel1cx/eslint-react/tree/main/packages/plugins/eslint-plugin-react-x) and [eslint-plugin-react-dom](https://github.com/Rel1cx/eslint-react/tree/main/packages/plugins/eslint-plugin-react-dom) for React-specific lint rules:

```js
// eslint.config.js
import reactX from 'eslint-plugin-react-x'
import reactDom from 'eslint-plugin-react-dom'

export default defineConfig([
  globalIgnores(['dist']),
  {
    files: ['**/*.{ts,tsx}'],
    extends: [
      // Other configs...
      // Enable lint rules for React
      reactX.configs['recommended-typescript'],
      // Enable lint rules for React DOM
      reactDom.configs.recommended,
    ],
    languageOptions: {
      parserOptions: {
        project: ['./tsconfig.node.json', './tsconfig.app.json'],
        tsconfigRootDir: import.meta.dirname,
      },
      // other options...
    },
  },
])
```
````

### `package.json`

````json
{
  "name": "vite-react-ts-fullstack",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "lint": "eslint .",
    "preview": "vite preview"
  },
  "dependencies": {
    "@supabase/supabase-js": "^2.99.1",
    "@tailwindcss/vite": "^4.2.1",
    "framer-motion": "^12.35.0",
    "lucide-react": "^0.577.0",
    "react": "^19.2.0",
    "react-dom": "^19.2.0",
    "react-router-dom": "^7.13.1",
    "tailwindcss": "^4.2.1"
  },
  "devDependencies": {
    "@eslint/js": "^9.39.1",
    "@types/node": "^24.19.1",
    "@types/react": "^19.2.7",
    "@types/react-dom": "^19.2.3",
    "@vitejs/plugin-react": "^5.1.1",
    "eslint": "^9.39.1",
    "eslint-plugin-react-hooks": "^7.0.1",
    "eslint-plugin-react-refresh": "^0.4.24",
    "globals": "^16.5.0",
    "typescript": "~5.9.3",
    "typescript-eslint": "^8.48.0",
    "vite": "^7.3.1"
  }
}
````

### `tsconfig.json`

````json
{
  "files": [],
  "references": [
    { "path": "./tsconfig.app.json" },
    { "path": "./tsconfig.node.json" }
  ]
}
````

### `tsconfig.app.json`

````json
{
  "compilerOptions": {
    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.app.tsbuildinfo",
    "target": "ES2022",
    "useDefineForClassFields": true,
    "lib": ["ES2022", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "types": ["vite/client", "node"],
    "skipLibCheck": true,
    "allowJs": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "moduleDetection": "force",
    "noEmit": true,
    "jsx": "react-jsx",
    "strict": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["src"]
}
````

### `tsconfig.node.json`

````json
{
  "compilerOptions": {
    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.node.tsbuildinfo",
    "target": "ES2023",
    "lib": ["ES2023"],
    "module": "ESNext",
    "types": ["node"],
    "skipLibCheck": true,

    /* Bundler mode */
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "verbatimModuleSyntax": true,
    "moduleDetection": "force",
    "noEmit": true,

    /* Linting */
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "erasableSyntaxOnly": true,
    "noFallthroughCasesInSwitch": true,
    "noUncheckedSideEffectImports": true
  },
  "include": ["vite.config.ts"]
}
````

### `vite.config.ts`

````typescript
import { defineConfig, loadEnv } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

// https://vite.dev/config/
export default defineConfig(async ({ mode }) => {
  const plugins = [react(), tailwindcss()];
  try {
    // @ts-ignore
    const m = await import('./.vite-source-tags.js');
    plugins.push(m.sourceTags());
  } catch {}

  const env = loadEnv(mode, process.cwd(), ['VITE_', 'NEXT_PUBLIC_']);
  const processEnvDefines: Record<string, string> = {};
  for (const [key, value] of Object.entries(env)) {
    processEnvDefines[`process.env.${key}`] = JSON.stringify(value);
  }

  return {
    plugins,
    envPrefix: ['VITE_', 'NEXT_PUBLIC_'],
    define: processEnvDefines,
  };
})
````

### `eslint.config.js`

````javascript
import js from '@eslint/js'
import globals from 'globals'
import reactHooks from 'eslint-plugin-react-hooks'
import reactRefresh from 'eslint-plugin-react-refresh'
import tseslint from 'typescript-eslint'
import { defineConfig, globalIgnores } from 'eslint/config'

export default defineConfig([
  globalIgnores(['dist']),
  {
    files: ['**/*.{ts,tsx}'],
    extends: [
      js.configs.recommended,
      tseslint.configs.recommended,
      reactHooks.configs.flat.recommended,
      reactRefresh.configs.vite,
    ],
    languageOptions: {
      ecmaVersion: 2020,
      globals: globals.browser,
    },
  },
])
````

### `index.html`

````html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet" />
    <meta name="description" content="Biko Markets — a self-hosted, multi-brand marketing OS: brand context, 30-day calendars, a human approval gate, strategy evolution, automatic analytics ingestion and a learning layer that reads the web and public repos." />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Biko Markets · self-hosted multi-brand marketing OS</title>
    <script data-arena-recording="true">(function(){
"use strict";
var SK="__arena_rec",RRWEB_CDN="https://cdn.jsdelivr.net/npm/rrweb@2.0.0-alpha.4/dist/rrweb.min.js";
var MAX_RECORDING_MS=600000,MAX_RRWEB_EVENTS=30000,MAX_INTERACTIONS=5000,MAX_CURSOR_POINTS=10000,recStopped=false;
var stored=null;try{var raw=sessionStorage.getItem(SK);if(raw)stored=JSON.parse(raw);}catch(ex){}
var meta=stored?stored.m||null:null,rrwebEvents=stored?stored.r||[]:[],rrwebStarted=false,startTime=stored?stored.st||Date.now():Date.now();
var interactions=stored?stored.i||[]:[],cursorPath=stored?stored.c||[]:[],lastCursorSample=0,lastScrollSample=0;
var pageHeight=document.documentElement.scrollHeight;
var viewport={width:window.innerWidth,height:window.innerHeight};
function isCapped(){if(recStopped)return true;if(Date.now()-startTime>=MAX_RECORDING_MS){recStopped=true;return true;}return false;}
function persist(){try{var d=JSON.stringify({r:rrwebEvents,i:interactions,c:cursorPath,m:meta,st:startTime});sessionStorage.setItem(SK,d);}catch(ex){rrwebEvents=rrwebEvents.slice(Math.floor(rrwebEvents.length/2));try{sessionStorage.setItem(SK,JSON.stringify({r:rrwebEvents,i:interactions,c:cursorPath,m:meta,st:startTime}));}catch(ex2){}}}
setInterval(persist,5000);
window.addEventListener("resize",function(){viewport={width:window.innerWidth,height:window.innerHeight};pageHeight=document.documentElement.scrollHeight;});
document.addEventListener("click",function(e){if(isCapped()||interactions.length>=MAX_INTERACTIONS)return;var el=e.target;var tag=el.tagName?el.tagName.toLowerCase():"";var text=(el.textContent||"").trim().substring(0,80);var classes=el.className&&typeof el.className==="string"?el.className.substring(0,120):"";interactions.push({type:"click",t:Date.now()-startTime,x:Math.round(e.clientX),y:Math.round(e.clientY),element:{tag:tag,text:text,classes:classes}});},true);
window.addEventListener("scroll",function(){if(isCapped()||interactions.length>=MAX_INTERACTIONS)return;var now=Date.now();if(now-lastScrollSample<200)return;lastScrollSample=now;var scrollY=Math.round(window.scrollY||window.pageYOffset||0);var depthPct=pageHeight>viewport.height?Math.min(100,Math.round(((scrollY+viewport.height)/pageHeight)*100)):100;interactions.push({type:"scroll",t:now-startTime,y:scrollY,depth_pct:depthPct});},{passive:true});
document.addEventListener("mousemove",function(e){if(isCapped()||cursorPath.length>=MAX_CURSOR_POINTS)return;var now=Date.now();if(now-lastCursorSample<250)return;lastCursorSample=now;cursorPath.push([Math.round(e.clientX),Math.round(e.clientY),now-startTime]);},{passive:true});
document.addEventListener("keydown",function(e){if(isCapped()||interactions.length>=MAX_INTERACTIONS)return;if(e.target&&(e.target.tagName==="INPUT"||e.target.tagName==="TEXTAREA"))return;interactions.push({type:"keydown",t:Date.now()-startTime,key:e.key});},true);
function buildAnalytics(){if(!meta)return null;var ph=document.documentElement.scrollHeight;var maxScroll=0,clickElements={},firstClick=null,firstScroll=null,totalDistance=0;for(var i=0;i<interactions.length;i++){var ev=interactions[i];if(ev.type==="scroll"){if(ev.depth_pct>maxScroll)maxScroll=ev.depth_pct;if(!firstScroll)firstScroll=ev.t;}if(ev.type==="click"){if(!firstClick)firstClick=ev.t;var key=ev.element.tag+":"+ev.element.text.substring(0,30);clickElements[key]=true;}}for(var j=1;j<cursorPath.length;j++){var dx=cursorPath[j][0]-cursorPath[j-1][0];var dy=cursorPath[j][1]-cursorPath[j-1][1];totalDistance+=Math.sqrt(dx*dx+dy*dy);}var duration=Date.now()-startTime;var clickHeatmap=[];for(var k=0;k<interactions.length;k++){if(interactions[k].type==="click")clickHeatmap.push([interactions[k].x,interactions[k].y]);}return{generation_id:meta.generationId,tournament_id:meta.tournamentId,started_at:new Date(startTime).toISOString(),ended_at:new Date().toISOString(),duration_ms:duration,viewport:viewport,page_height:ph,interactions:interactions,cursor_path:cursorPath,click_heatmap:clickHeatmap,summary:{total_clicks:clickHeatmap.length,total_scrolls:interactions.filter(function(e){return e.type==="scroll";}).length,max_scroll_depth_pct:maxScroll,unique_elements_clicked:Object.keys(clickElements).length,time_to_first_click_ms:firstClick,time_to_first_scroll_ms:firstScroll,cursor_distance_px:Math.round(totalDistance),active_time_ms:duration}};}
function loadRrweb(){if(rrwebStarted)return;rrwebStarted=true;var s=document.createElement("script");s.src=RRWEB_CDN;s.onload=function(){var rec=(window.rrweb&&window.rrweb.record)||window.rrwebRecord;if(!rec)return;rec({emit:function(event){if(rrwebEvents.length>=MAX_RRWEB_EVENTS||isCapped())return;rrwebEvents.push(event);}});};s.onerror=function(){};document.head.appendChild(s);}
window.addEventListener("message",function(e){if(!e.data||typeof e.data.type!=="string")return;if(e.data.type==="arena:init"){if(!meta)startTime=Date.now();meta={generationId:e.data.generationId||e.data.modelId,tournamentId:e.data.tournamentId};persist();loadRrweb();if(e.source)e.source.postMessage({type:"arena:init-ack",generationId:meta.generationId},"*");}if(e.data.type==="arena:flush"){var resp={type:"arena:recording-data",generationId:meta?meta.generationId:null,rrwebEvents:rrwebEvents,analytics:buildAnalytics()};try{sessionStorage.removeItem(SK);}catch(ex){}if(e.source)e.source.postMessage(resp,"*");}});
loadRrweb();
})();</script>
  <script data-arena-views="true">(function(){var isTop=false;try{isTop=window.self===window.top;}catch(e){}if(!isTop)return;window.__ARENA_META={generationId:"claude-opus-5",tournamentId:"bfdef05c-abf5-415c-9880-8253a6dda948"};var payload={tournamentId:"bfdef05c-abf5-415c-9880-8253a6dda948",modelId:"claude-opus-5"};try{var r=document.referrer;if(r){var u=new URL(r);payload.referrerDomain=u.hostname;}}catch(e){}try{var vid=null;try{vid=localStorage.getItem('arena_vid');}catch(e){}if(!vid){vid=typeof crypto!=="undefined"&&crypto.randomUUID?crypto.randomUUID():(Date.now().toString(36)+Math.random().toString(36).slice(2)).slice(0,32);try{localStorage.setItem('arena_vid',vid);}catch(e){}}if(vid)payload.viewerId=vid;}catch(e){}try{fetch("https://www.designarena.ai/api/agon/page-views",{"method":"POST","headers":{"Content-Type":"application/json"},"body":JSON.stringify(payload),"keepalive":true});}catch(e){}})();</script>
  <script>
    // Set the theme before first paint, so a light-mode user never sees a
    // dark flash while the app boots.
    (function () {
      try {
        var saved = localStorage.getItem('biko-theme');
        var theme =
          saved === 'light' || saved === 'dark'
            ? saved
            : window.matchMedia('(prefers-color-scheme: light)').matches
              ? 'light'
              : 'dark';
        document.documentElement.setAttribute('data-theme', theme);
        document.documentElement.style.colorScheme = theme;
      } catch (e) {
        document.documentElement.setAttribute('data-theme', 'dark');
      }
    })();
  </script>
</head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
      <script data-element-picker>/**
 * Agon Element Picker — injected into the preview iframe.
 *
 * Two modes, both driven by postMessage from the parent:
 *
 * Inspect mode (click-to-select for AI chat prefill):
 *   Parent -> iframe:  { type: 'inspect:mode', enabled: true/false }
 *   iframe -> Parent:  { type: 'element:selected', file, line, column, tag, text, classes, id }
 *
 * Edit mode (WYSIWYG text editing):
 *   Parent -> iframe:  { type: 'arena:edit-mode', enabled: true/false }
 *   Parent -> iframe:  { type: 'arena:set-text', domPath, text }   // undo/redo
 *   iframe -> Parent:  { type: 'arena:text-edit', source: {file,line,col}|null,
 *                        tag, oldText, newText, domPath, ts }
 *
 * Capability handshake (parent shows edit UI only when the build is tagged):
 *   Parent -> iframe:  { type: 'arena:init', ... }   (already sent for recording)
 *   iframe -> Parent:  { type: 'arena:edit-capability', textEdit: true, tagged: bool }
 *
 * Source locations come from data-source-loc="file:line:col" attributes added
 * by the vite source-tags plugin (data-agon-source is read as a legacy fallback).
 */
(function () {
  'use strict';

  // Capability markers — bumped whenever the picker gains behavior that older
  // baked-in copies lack, so visual_picker_inject._refresh_stale_picker knows
  // to re-inline this version.
  //   arena:link-edit     — editing link / <a> text
  //   arena:textnode-edit — editing a single text node inside a mixed-content
  //                         element (e.g. <h1>Text<span>..</span></h1>)
  //   arena:header-edit   — edit `user-select:none` headers/nav; box-only
  //                         highlight (no source/tag label)
  //   arena:multirun-edit — patch the exact text run of a multi-run element
  //                         (e.g. lines split by <br/>), via runIndex
  // marker: arena:link-edit arena:textnode-edit arena:header-edit arena:multirun-edit

  var SOURCE_ATTR = 'data-source-loc';
  var LEGACY_SOURCE_ATTR = 'data-agon-source';

  var inspectEnabled = false;
  var editEnabled = false;
  var overlay = null;
  var label = null;
  var currentTarget = null;
  var activeEdit = null; // { element, oldText }

  function getSourceAttr(el) {
    return el.getAttribute(SOURCE_ATTR) || el.getAttribute(LEGACY_SOURCE_ATTR);
  }

  function createOverlay() {
    if (overlay) return;

    overlay = document.createElement('div');
    overlay.id = '__picker-overlay';
    overlay.style.cssText = [
      'position: fixed',
      'pointer-events: none',
      'z-index: 2147483647',
      'border: 2px solid #3b82f6',
      'background: rgba(59, 130, 246, 0.08)',
      'transition: all 0.05s ease-out',
      'display: none',
      'box-sizing: border-box',
    ].join(';');

    label = document.createElement('div');
    label.id = '__picker-label';
    label.style.cssText = [
      'position: fixed',
      'pointer-events: none',
      'z-index: 2147483647',
      'background: #1e40af',
      'color: #fff',
      'font: 11px/1.4 monospace',
      'padding: 2px 6px',
      'border-radius: 3px',
      'white-space: nowrap',
      'display: none',
      'max-width: 400px',
      'overflow: hidden',
      'text-overflow: ellipsis',
    ].join(';');

    document.body.appendChild(overlay);
    document.body.appendChild(label);
  }

  function removeOverlay() {
    if (overlay) { overlay.remove(); overlay = null; }
    if (label) { label.remove(); label = null; }
  }

  function isPickerNode(el) {
    return el === overlay || el === label ||
      el.id === '__picker-overlay' || el.id === '__picker-label';
  }

  function findSourceAttr(el) {
    while (el && el !== document.body && el !== document.documentElement) {
      var src = getSourceAttr(el);
      if (src) return { element: el, source: src };
      el = el.parentElement;
    }
    return null;
  }

  function parseSource(sourceStr) {
    // Format: "relative/path.tsx:line:col"
    var parts = sourceStr.split(':');
    if (parts.length < 3) return { file: sourceStr, line: 0, column: 0 };
    var col = parseInt(parts.pop(), 10);
    var line = parseInt(parts.pop(), 10);
    var file = parts.join(':'); // rejoin in case path has colons (unlikely but safe)
    return { file: file, line: line, column: col };
  }

  // Stable-enough CSS path so the parent can address this element for undo.
  function domPath(el) {
    var segs = [];
    while (el && el !== document.body && el.parentElement) {
      var i = 1;
      var sib = el;
      while ((sib = sib.previousElementSibling)) i++;
      segs.unshift(el.tagName.toLowerCase() + ':nth-child(' + i + ')');
      el = el.parentElement;
    }
    return 'body > ' + segs.join(' > ');
  }

  // An element is whole-text-editable when it owns at least one non-whitespace
  // text node and no element children — editing such an element via
  // contenteditable is safe. Mixed-content elements are handled per-text-node
  // (see resolveEditable / beginEditTextNode) instead.
  function isTextEditable(el) {
    if (!el || el.children.length > 0) return false;
    for (var i = 0; i < el.childNodes.length; i++) {
      var n = el.childNodes[i];
      if (n.nodeType === Node.TEXT_NODE && n.textContent.trim()) return true;
    }
    return false;
  }

  // The text node directly under a viewport point, if it holds real text.
  function textNodeAtPoint(x, y) {
    var node = null;
    if (document.caretPositionFromPoint) {
      var cp = document.caretPositionFromPoint(x, y);
      node = cp && cp.offsetNode;
    } else if (document.caretRangeFromPoint) {
      var r = document.caretRangeFromPoint(x, y);
      node = r && r.startContainer;
    }
    if (node && node.nodeType === Node.TEXT_NODE && node.textContent.trim()) {
      return node;
    }
    return null;
  }

  // First direct non-whitespace text child of an element, if any.
  function firstDirectTextNode(el) {
    if (!el) return null;
    for (var i = 0; i < el.childNodes.length; i++) {
      var n = el.childNodes[i];
      if (n.nodeType === Node.TEXT_NODE && n.textContent.trim()) return n;
    }
    return null;
  }

  // Resolve what a hover/click at (x, y) should edit:
  //   { kind: 'text', textNode, element }  — one text run inside a mixed element
  //   { kind: 'element', element }         — a whole pure-text element
  //   null                                 — nothing editable here
  function resolveEditable(target, x, y) {
    var tn = textNodeAtPoint(x, y);
    if (tn) {
      var p = tn.parentElement;
      // Only split out an individual text node when the element also has
      // element children (mixed content); pure-text elements use the cleaner
      // whole-element path below.
      if (p && !isPickerNode(p) && p.children.length > 0) {
        return { kind: 'text', textNode: tn, element: p };
      }
    }
    if (isTextEditable(target)) return { kind: 'element', element: target };
    // Fallback for mixed-content elements whose caret can't be hit-tested
    // (e.g. `user-select: none` headers/nav): edit the first direct text run.
    if (target && !isPickerNode(target) && target.children.length > 0) {
      var direct = firstDirectTextNode(target);
      if (direct) return { kind: 'text', textNode: direct, element: target };
    }
    return null;
  }

  // Viewport rect of a text node's contents (falls back to its parent).
  function rectOfTextNode(tn) {
    try {
      var r = document.createRange();
      r.selectNodeContents(tn);
      var rect = r.getBoundingClientRect();
      if (rect && (rect.width || rect.height)) return rect;
    } catch (e) { /* fall through */ }
    return tn.parentElement ? tn.parentElement.getBoundingClientRect() : null;
  }

  function applyHighlight(rect, editable, labelEl, showLabel) {
    if (!overlay || !rect) return;
    overlay.style.top = rect.top + 'px';
    overlay.style.left = rect.left + 'px';
    overlay.style.width = rect.width + 'px';
    overlay.style.height = rect.height + 'px';
    overlay.style.borderColor = editable ? '#10b981' : '#3b82f6';
    overlay.style.background = editable
      ? 'rgba(16, 185, 129, 0.08)' : 'rgba(59, 130, 246, 0.08)';
    overlay.style.display = 'block';

    // Edit mode shows just the highlight box — no source/tag label.
    if (!showLabel || !label) {
      if (label) label.style.display = 'none';
      return;
    }

    var tag = labelEl ? labelEl.tagName.toLowerCase() : 'text';
    var src = labelEl ? getSourceAttr(labelEl) : null;
    var labelText = '<' + tag + '>';
    if (src) {
      var parsed = parseSource(src);
      labelText += '  ' + parsed.file + ':' + parsed.line;
    }
    if (editable) labelText += '  ✎';
    label.textContent = labelText;
    label.style.background = editable ? '#065f46' : '#1e40af';

    // Position label above the highlight, or below if too close to top
    var labelTop = rect.top - 22;
    if (labelTop < 4) labelTop = rect.bottom + 4;
    label.style.top = labelTop + 'px';
    label.style.left = Math.max(4, rect.left) + 'px';
    label.style.display = 'block';
  }

  function highlightElement(el, editable, showLabel) {
    if (!el) return;
    applyHighlight(el.getBoundingClientRect(), editable, el, showLabel);
  }

  function hideOverlay() {
    if (overlay) overlay.style.display = 'none';
    if (label) label.style.display = 'none';
    currentTarget = null;
  }

  function postToParent(msg) {
    if (window.parent && window.parent !== window) {
      window.parent.postMessage(msg, '*');
    }
  }

  // ---------------------------------------------------------------- inspect

  function onMouseOver(e) {
    if (!inspectEnabled && !editEnabled) return;
    var target = e.target;
    if (isPickerNode(target)) return;
    if (activeEdit && target === activeEdit.element) { hideOverlay(); return; }

    if (editEnabled) {
      // Edit mode: highlight box only, no source/tag label (showLabel=false).
      var res = resolveEditable(target, e.clientX, e.clientY);
      if (res) {
        currentTarget = res.element;
        if (res.kind === 'text') {
          applyHighlight(rectOfTextNode(res.textNode), true, res.element, false);
        } else {
          highlightElement(res.element, true, false);
        }
      } else {
        currentTarget = target;
        highlightElement(target, false, false);
      }
      return;
    }

    var found = findSourceAttr(target);
    if (found) {
      currentTarget = found.element;
      highlightElement(found.element, false, true);
    } else {
      currentTarget = target;
      highlightElement(target, false, true);
    }
  }

  function onMouseOut(e) {
    if (!inspectEnabled && !editEnabled) return;
    var related = e.relatedTarget;
    if (related === overlay || related === label) return;
    if (!e.relatedTarget || e.relatedTarget === document) {
      hideOverlay();
    }
  }

  function onInspectClick(e) {
    if (!inspectEnabled) return;

    e.preventDefault();
    e.stopPropagation();
    e.stopImmediatePropagation();

    var target = e.target;
    if (isPickerNode(target)) return;

    var found = findSourceAttr(target);
    var element = found ? found.element : target;
    var sourceStr = found ? found.source : null;

    var info = {
      type: 'element:selected',
      tag: element.tagName.toLowerCase(),
      text: (element.textContent || '').trim().substring(0, 200),
      classes: element.className && typeof element.className === 'string'
        ? element.className.substring(0, 300) : '',
      id: element.id || '',
      file: null,
      line: null,
      column: null,
    };

    if (sourceStr) {
      var parsed = parseSource(sourceStr);
      info.file = parsed.file;
      info.line = parsed.line;
      info.column = parsed.column;
    }

    postToParent(info);
    console.log('[element-picker] Selected:', info);
  }

  function enableInspect() {
    if (inspectEnabled) return;
    if (editEnabled) disableEdit();
    inspectEnabled = true;
    createOverlay();
    document.addEventListener('mouseover', onMouseOver, true);
    document.addEventListener('mouseout', onMouseOut, true);
    document.addEventListener('click', onInspectClick, true);
    document.body.style.cursor = 'crosshair';
    console.log('[element-picker] Inspect mode ON');
  }

  function disableInspect() {
    if (!inspectEnabled) return;
    inspectEnabled = false;
    document.removeEventListener('mouseover', onMouseOver, true);
    document.removeEventListener('mouseout', onMouseOut, true);
    document.removeEventListener('click', onInspectClick, true);
    hideOverlay();
    removeOverlay();
    document.body.style.cursor = '';
    console.log('[element-picker] Inspect mode OFF');
  }

  // ------------------------------------------------------------------- edit

  function commitEdit() {
    if (!activeEdit) return;
    // For text-node edits the contenteditable target is a temporary wrapper
    // span, but the source location + tag belong to the element that owns the
    // text (sourceEl). childIndex addresses the specific text run for undo.
    var editEl = activeEdit.element;
    var srcEl = activeEdit.kind === 'text' ? activeEdit.sourceEl : editEl;
    var childIndex = activeEdit.kind === 'text' ? activeEdit.childIndex : null;
    var runIndex = activeEdit.kind === 'text' ? activeEdit.textRunIndex : null;
    var oldText = activeEdit.oldText;
    var newText = editEl.textContent;
    endEdit();

    if (newText === oldText) return;

    var sourceStr = getSourceAttr(srcEl);
    postToParent({
      type: 'arena:text-edit',
      source: sourceStr ? parseSource(sourceStr) : null,
      tag: srcEl.tagName.toLowerCase(),
      oldText: oldText,
      newText: newText,
      domPath: domPath(srcEl),
      childIndex: childIndex,
      runIndex: runIndex,
      ts: Date.now(),
    });
  }

  function cancelEdit() {
    if (!activeEdit) return;
    activeEdit.element.textContent = activeEdit.oldText;
    endEdit();
  }

  function endEdit() {
    if (!activeEdit) return;
    var el = activeEdit.element;
    el.removeAttribute('contenteditable');
    el.style.outline = activeEdit.prevOutline;
    el.style.removeProperty('user-select');
    el.style.removeProperty('-webkit-user-select');
    el.removeEventListener('blur', onEditBlur);
    el.removeEventListener('keydown', onEditKeydown);
    // Text-node edits: unwrap the temporary span back into a plain text node so
    // the DOM structure matches the (now-edited) source.
    if (activeEdit.kind === 'text' && el.parentNode) {
      el.parentNode.replaceChild(document.createTextNode(el.textContent), el);
    }
    // Restore the href we stashed while editing a link (see beginEdit).
    if (activeEdit.anchor && activeEdit.prevHref != null) {
      activeEdit.anchor.setAttribute('href', activeEdit.prevHref);
    }
    activeEdit = null;
  }

  function onEditBlur() {
    commitEdit();
  }

  function onEditKeydown(e) {
    e.stopPropagation();
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      commitEdit();
    } else if (e.key === 'Escape') {
      e.preventDefault();
      cancelEdit();
    }
  }

  // Nearest enclosing link whose href should be neutralized while editing, so a
  // click (caret placement) or Enter (commit) doesn't navigate away. Restored
  // in endEdit; JS-driven router navigation is suppressed in onEditClick.
  function stashAnchorHref(el) {
    var anchor = el.tagName === 'A' ? el : (el.closest ? el.closest('a') : null);
    var prevHref = anchor && anchor.hasAttribute('href') ? anchor.getAttribute('href') : null;
    if (anchor && prevHref != null) anchor.removeAttribute('href');
    return { anchor: prevHref != null ? anchor : null, prevHref: prevHref };
  }

  // Turn `el` into a focused, select-all contenteditable region.
  function activateEditable(el) {
    try {
      el.setAttribute('contenteditable', 'plaintext-only');
      if (!el.isContentEditable) el.setAttribute('contenteditable', 'true');
    } catch (err) {
      el.setAttribute('contenteditable', 'true');
    }
    el.style.outline = '2px solid #10b981';
    // Headers/nav are frequently `user-select: none`, which also blocks
    // contenteditable editing; force it on (important beats class styles) for
    // the duration of the edit. Cleared in endEdit (element) / discarded with
    // the wrapper (text).
    el.style.setProperty('user-select', 'text', 'important');
    el.style.setProperty('-webkit-user-select', 'text', 'important');
    el.addEventListener('blur', onEditBlur);
    el.addEventListener('keydown', onEditKeydown);
    el.focus();

    // Select all text so a replacement starts with a clean slate
    try {
      var range = document.createRange();
      range.selectNodeContents(el);
      var sel = window.getSelection();
      sel.removeAllRanges();
      sel.addRange(range);
    } catch (err) { /* selection is best-effort */ }

    hideOverlay();
  }

  // Edit a whole pure-text element in place.
  function beginEdit(el) {
    if (activeEdit) commitEdit();
    var href = stashAnchorHref(el);
    activeEdit = {
      kind: 'element',
      element: el,
      oldText: el.textContent,
      prevOutline: el.style.outline,
      anchor: href.anchor,
      prevHref: href.prevHref,
    };
    activateEditable(el);
  }

  // Edit a single text run inside a mixed-content element (e.g. the leading
  // text of <h1>Text<span>..</span></h1>). The run is wrapped in a temporary
  // span so only it becomes editable; the wrapper is removed in endEdit, and
  // the edit is reported against the owning element's source location.
  function beginEditTextNode(textNode, sourceEl) {
    if (activeEdit) commitEdit();

    var parent = textNode.parentElement;
    var childIndex = Array.prototype.indexOf.call(parent.childNodes, textNode);
    // Index of this text node among the parent's non-whitespace direct text
    // runs — lets the server patch the exact run of a multi-run element
    // (e.g. <h1>A<br/>B<br/>C</h1>), not just the first.
    var textRunIndex = 0;
    for (var k = 0; k < parent.childNodes.length; k++) {
      var cn = parent.childNodes[k];
      if (cn === textNode) break;
      if (cn.nodeType === Node.TEXT_NODE && cn.textContent.trim()) textRunIndex++;
    }
    var oldText = textNode.textContent;
    var href = stashAnchorHref(parent);

    var wrap = document.createElement('span');
    wrap.setAttribute('data-agon-edit-wrap', '');
    parent.replaceChild(wrap, textNode);
    wrap.appendChild(textNode);

    activeEdit = {
      kind: 'text',
      element: wrap,
      sourceEl: sourceEl || parent,
      childIndex: childIndex,
      textRunIndex: textRunIndex,
      oldText: oldText,
      prevOutline: wrap.style.outline,
      anchor: href.anchor,
      prevHref: href.prevHref,
    };
    activateEditable(wrap);
  }

  function onEditClick(e) {
    if (!editEnabled) return;

    var target = e.target;
    if (isPickerNode(target)) return;

    // Clicks inside the element being edited behave normally (caret moves).
    // When editing link text, still swallow the event so the app's own click
    // handlers (e.g. router <Link> navigation) don't fire — caret placement is
    // the browser default action and survives stopImmediatePropagation.
    if (activeEdit && (target === activeEdit.element || activeEdit.element.contains(target))) {
      if (activeEdit.anchor) {
        e.stopPropagation();
        e.stopImmediatePropagation();
      }
      return;
    }

    e.preventDefault();
    e.stopPropagation();
    e.stopImmediatePropagation();

    if (activeEdit) commitEdit();
    var res = resolveEditable(target, e.clientX, e.clientY);
    if (res && res.kind === 'text') {
      beginEditTextNode(res.textNode, res.element);
    } else if (res && res.kind === 'element') {
      beginEdit(res.element);
    }
  }

  function enableEdit() {
    if (editEnabled) return;
    if (inspectEnabled) disableInspect();
    editEnabled = true;
    createOverlay();
    document.addEventListener('mouseover', onMouseOver, true);
    document.addEventListener('mouseout', onMouseOut, true);
    document.addEventListener('click', onEditClick, true);
    document.body.style.cursor = 'text';
    console.log('[element-picker] Edit mode ON');
  }

  function disableEdit() {
    if (!editEnabled) return;
    if (activeEdit) commitEdit();
    editEnabled = false;
    document.removeEventListener('mouseover', onMouseOver, true);
    document.removeEventListener('mouseout', onMouseOut, true);
    document.removeEventListener('click', onEditClick, true);
    hideOverlay();
    removeOverlay();
    document.body.style.cursor = '';
    console.log('[element-picker] Edit mode OFF');
  }

  // Parent-driven text set, used for undo/redo of committed edits. When
  // childIndex is provided the edit targeted a single text run of a
  // mixed-content element, so only that child node is restored (setting the
  // element's textContent would clobber its sibling elements).
  function setText(path, text, childIndex) {
    var el = null;
    try { el = document.querySelector(path); } catch (err) { /* bad selector */ }
    if (!el) {
      console.warn('[element-picker] arena:set-text target not found:', path);
      return;
    }
    if (activeEdit && activeEdit.element === el) cancelEdit();
    if (childIndex != null && el.childNodes[childIndex]) {
      el.childNodes[childIndex].textContent = text;
    } else {
      el.textContent = text;
    }
  }

  function reportCapability() {
    var tagged = !!document.querySelector(
      '[' + SOURCE_ATTR + '], [' + LEGACY_SOURCE_ATTR + ']'
    );
    postToParent({ type: 'arena:edit-capability', textEdit: true, tagged: tagged });
  }

  // ---------------------------------------------------------------- wiring

  window.addEventListener('message', function (e) {
    if (!e.data || typeof e.data.type !== 'string') return;

    switch (e.data.type) {
      case 'inspect:mode':
        if (e.data.enabled) enableInspect();
        else disableInspect();
        break;
      case 'arena:edit-mode':
        if (e.data.enabled) enableEdit();
        else disableEdit();
        break;
      case 'arena:set-text':
        setText(e.data.domPath, e.data.text, e.data.childIndex);
        break;
      case 'arena:init':
        reportCapability();
        break;
    }
  });

  // Also support toggling via keyboard for standalone testing:
  //   Alt+Shift+I — inspect mode, Alt+Shift+E — edit mode
  document.addEventListener('keydown', function (e) {
    if (e.altKey && e.shiftKey && e.key === 'I') {
      inspectEnabled ? disableInspect() : enableInspect();
    } else if (e.altKey && e.shiftKey && e.key === 'E') {
      editEnabled ? disableEdit() : enableEdit();
    }
  });

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', reportCapability);
  } else {
    reportCapability();
  }

  console.log('[element-picker] Loaded. inspect:mode / arena:edit-mode (or Alt+Shift+I / Alt+Shift+E).');
})();
</script>
  </body>
</html>
````

### `vercel.json`

````json
{
  "rewrites": [
    {
      "source": "/((?!api/).*)",
      "destination": "/index.html"
    }
  ]
}
````

### `.vite-source-tags.js`

````javascript
/**
 * Vite plugin that adds data-source-loc="file:line:col" attributes to every
 * JSX element at compile time. This enables the element picker to map rendered
 * DOM nodes back to their source file and line number.
 *
 * Active in both dev and build so the element picker works on deployed previews.
 *
 * This file is the canonical source; it is shipped as a `.vite-source-tags.js`
 * dotfile inside generated workspaces (see visual_picker.py and the
 * pool-replenisher / worker-executor Dockerfiles). Keep the dotfile copy at
 * ../webapps/.vite-source-tags.js byte-identical to this file.
 *
 * Uses @babel/parser, @babel/traverse, and @babel/generator which are already
 * transitive dependencies of @vitejs/plugin-react (no extra install needed).
 */

import { parse } from '@babel/parser';
import _traverse from '@babel/traverse';
import _generate from '@babel/generator';
import * as t from '@babel/types';

// Handle CJS default export interop
const traverse = _traverse.default || _traverse;
const generate = _generate.default || _generate;

export function sourceTags() {
  let projectRoot = '';

  return {
    name: 'vite-source-tags',
    enforce: 'pre',

    configResolved(config) {
      projectRoot = config.root;
    },

    transform(code, id) {
      if (!/\.[jt]sx$/.test(id)) return null;
      if (id.includes('node_modules')) return null;

      let ast;
      try {
        ast = parse(code, {
          sourceType: 'module',
          plugins: ['jsx', 'typescript'],
        });
      } catch {
        return null;
      }

      let modified = false;

      traverse(ast, {
        JSXOpeningElement(path) {
          const node = path.node;

          // Skip fragments (<> / <React.Fragment>)
          if (t.isJSXIdentifier(node.name) && node.name.name === 'Fragment') return;
          if (t.isJSXMemberExpression(node.name) &&
              t.isJSXIdentifier(node.name.property) &&
              node.name.property.name === 'Fragment') return;
          if (!node.name.name && t.isJSXNamespacedName(node.name)) return;

          const loc = node.loc;
          if (!loc) return;

          // Skip if already tagged (avoid double-transform on HMR)
          const alreadyTagged = node.attributes.some(
            attr => t.isJSXAttribute(attr) &&
                    t.isJSXIdentifier(attr.name) &&
                    attr.name.name === 'data-source-loc'
          );
          if (alreadyTagged) return;

          const relPath = id.startsWith(projectRoot)
            ? id.slice(projectRoot.length + 1)
            : id;

          const value = `${relPath}:${loc.start.line}:${loc.start.column}`;

          node.attributes.push(
            t.jsxAttribute(
              t.jsxIdentifier('data-source-loc'),
              t.stringLiteral(value)
            )
          );

          modified = true;
        },
      });

      if (!modified) return null;

      const output = generate(ast, { retainLines: true }, code);
      return { code: output.code, map: output.map };
    },
  };
}

// Back-compat alias: older injected vite.config templates imported this name.
export const agonSourceTags = sourceTags;
````

### `.gitignore`

````text
# Logs
logs
*.log
npm-debug.log*
yarn-debug.log*
yarn-error.log*
pnpm-debug.log*
lerna-debug.log*

node_modules
dist
dist-ssr
*.local

# Editor directories and files
.vscode/*
!.vscode/extensions.json
.idea
.DS_Store
*.suo
*.ntvs*
*.njsproj
*.sln
*.sw?
.vite-source-tags.js

# Self-Evolving Marketing OS backend
backend/data/
backend/**/__pycache__/
backend/.pytest_cache/
backend/.env
*.py[cod]
````

### `docker-compose.yml`

````yaml
# Self-Evolving Marketing OS — free and self-hosted.
# Everything runs locally: SQLite on a volume, Ollama for inference, SQLite
# FTS5 for retrieval and the free Telegram Bot API. No paid APIs, no cloud
# services and no SaaS subscriptions are referenced anywhere in this file.
#
#   docker compose up            api + dashboard on http://localhost:8000
#   docker compose --profile ai up      also pulls and runs Ollama
#   docker compose --profile bot up     also runs the Telegram bot
#   docker compose --profile test run --rm tests

services:
  app:
    build: ./backend
    container_name: marketing-os-app
    ports:
      - "8000:8000"
    environment:
      # Default provider is mock so the stack runs fully offline out of the box.
      # Switch to ollama once `docker compose --profile ai up` has pulled a model.
      LLM_PROVIDER: ${LLM_PROVIDER:-mock}
      OLLAMA_BASE_URL: http://ollama:11434
      OLLAMA_MODEL: ${OLLAMA_MODEL:-llama3.1:8b}
      OPENAI_COMPATIBLE_BASE_URL: ${OPENAI_COMPATIBLE_BASE_URL:-http://localhost:8080/v1}
      VECTOR_BACKEND: ${VECTOR_BACKEND:-fts5}
      # The system-map knobs: the QA gate and the default funnel mix.
      QA: ${QA:-on}
      FUNNEL_MIX: ${FUNNEL_MIX:-50,30,15,5}
      # Free-tier failover. A blank key means that provider is skipped;
      # Ollama needs none and is the floor the chain always lands on.
      GROQ_API_KEY: ${GROQ_API_KEY:-}
      GEMINI_API_KEY: ${GEMINI_API_KEY:-}
      OPENROUTER_API_KEY: ${OPENROUTER_API_KEY:-}
      EMBEDDING_MODEL: ${EMBEDDING_MODEL:-sentence-transformers/all-MiniLM-L6-v2}
      DATABASE_URL: sqlite:////srv/data/marketing_os.db
      CHROMA_DIR: /srv/data/chroma
      INBOX_DIR: /srv/data/inbox
      PLAYBOOKS_DIR: /srv/knowledge/playbooks
      SEED_ON_STARTUP: ${SEED_ON_STARTUP:-true}
      SCHEDULER_ENABLED: ${SCHEDULER_ENABLED:-true}
      AUTO_EVOLVE: ${AUTO_EVOLVE:-false}
    volumes:
      - marketing-os-data:/srv/data
    healthcheck:
      test: ["CMD-SHELL", "python -c \"import urllib.request;urllib.request.urlopen('http://localhost:8000/healthz')\""]
      interval: 30s
      timeout: 5s
      retries: 5
      start_period: 20s
    restart: unless-stopped

  ollama:
    image: ollama/ollama:latest
    container_name: marketing-os-ollama
    profiles: ["ai"]
    ports:
      - "11434:11434"
    volumes:
      - ollama-models:/root/.ollama
    restart: unless-stopped

  bot:
    build: ./backend
    container_name: marketing-os-bot
    profiles: ["bot"]
    depends_on:
      - app
    environment:
      API_BASE_URL: http://app:8000
      TELEGRAM_BOT_TOKEN: ${TELEGRAM_BOT_TOKEN:-}
      TELEGRAM_ALLOWED_CHAT_IDS: ${TELEGRAM_ALLOWED_CHAT_IDS:-}
      DATABASE_URL: sqlite:////srv/data/marketing_os.db
    volumes:
      - marketing-os-data:/srv/data
    command: ["python", "-m", "app.telegram_bot"]
    restart: unless-stopped

  tests:
    build: ./backend
    container_name: marketing-os-tests
    profiles: ["test"]
    environment:
      LLM_PROVIDER: mock
    command: ["python", "-m", "pytest"]

volumes:
  ollama-models:
  marketing-os-data:
````

### `backend/.env.example`

````text
# Self-Evolving Marketing OS — example environment.
# Copy to .env. Every default works offline, with no account and no cost.

# --- AI provider --------------------------------------------------------
# mock              = deterministic stand-in, no model required (default)
# ollama            = real local inference through an Ollama instance
# openai_compatible = a local OpenAI-shaped server (llama.cpp, LM Studio, vLLM)
LLM_PROVIDER=mock

# --- free-tier failover: Groq → Gemini → OpenRouter → Ollama -------------
# Leave a key blank and that provider is skipped. Ollama is the floor and
# needs no key, so the chain always has somewhere to land.
GROQ_API_KEY=
GROQ_MODEL=llama-3.3-70b-versatile
GROQ_QUOTA=1000

GEMINI_API_KEY=
GEMINI_MODEL=gemini-2.0-flash
GEMINI_QUOTA=1000

OPENROUTER_API_KEY=
OPENROUTER_MODEL=deepseek/deepseek-r1:free
OPENROUTER_QUOTA=1000

OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1:8b
OLLAMA_QUOTA=100000

# A local OpenAI-shaped server, used when LLM_PROVIDER=openai_compatible.
OPENAI_COMPATIBLE_BASE_URL=http://localhost:8080/v1
OPENAI_COMPATIBLE_MODEL=local-model

# --- QA gate ------------------------------------------------------------
# QA=off disables both stages. The deterministic numeric scan is L0 frozen
# while QA is on: it cannot be weakened, only switched off wholesale.
QA=on

# --- funnel -------------------------------------------------------------
# TOFU, MOFU, BOFU, retention. Must be four numbers; they are normalised.
FUNNEL_MIX=50,30,15,5

# --- knowledge ----------------------------------------------------------
PLAYBOOKS_DIR=./knowledge/playbooks
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
VECTOR_BACKEND=fts5
CHROMA_DIR=./data/chroma

# --- database -----------------------------------------------------------
# SQLite by default: one file, no server, nothing to pay for.
DATABASE_URL=sqlite:///./data/marketing_os.db
SQL_ECHO=false

# --- scheduler ----------------------------------------------------------
SCHEDULER_ENABLED=false
AUTO_EVOLVE=false
INGESTION_INTERVAL_MINUTES=30
EVALUATION_INTERVAL_MINUTES=60
EVOLUTION_INTERVAL_MINUTES=180
REMINDER_INTERVAL_MINUTES=360
PACING_INTERVAL_MINUTES=120
ANOMALY_INTERVAL_MINUTES=120
INBOX_DIR=./data/inbox

# --- telegram (free Bot API, token from @BotFather) ---------------------
TELEGRAM_BOT_TOKEN=
TELEGRAM_ALLOWED_CHAT_IDS=
TELEGRAM_POLL_TIMEOUT=30
API_BASE_URL=http://localhost:8000/api

# --- security (set before exposing this beyond localhost) ---------------
# No token = single-owner local mode. Generate one with:
#   python -c "import secrets; print(secrets.token_urlsafe(32))"
OWNER_TOKEN=
OWNER_NAME=owner
# Extra tokens, scoped per brand: name:token:brand_ids
API_TOKENS=
BIND_ADDRESS=127.0.0.1:8000
PUBLIC_URL=
````

### `backend/Dockerfile`

````text
# Self-hosted image. Nothing here reaches a paid service.
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /srv

COPY requirements.txt ./
# CPU-only torch keeps the image small; sentence-transformers pulls torch in and
# the GPU wheels are not needed for local playbook embeddings.
RUN pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu torch \
 && pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /srv/data /srv/data/inbox
VOLUME ["/srv/data"]

EXPOSE 8000

# API + dashboard. The scheduler starts inside the app when SCHEDULER_ENABLED=true.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
````

### `backend/.dockerignore`

````text
# Keep the image clean and reproducible: never bake a local database, a real
# .env, or build artefacts into it. The container creates /srv/data itself and
# mounts it as a volume.
data/
*.db
*.db-wal
*.db-shm
.env
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
.ruff_cache/
.mypy_cache/
htmlcov/
.coverage
````

### `backend/README.md`

````markdown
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
````

### `backend/pyproject.toml`

````toml
[project]
name = "marketing-os"
version = "1.0.0"
description = "Self-Evolving Marketing OS — free, self-hosted. Every campaign is a versioned organism."
requires-python = ">=3.11"

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["."]
addopts = "-q --strict-markers"
filterwarnings = ["error::DeprecationWarning:app.*"]

[tool.ruff]
line-length = 110
target-version = "py311"
````

### `backend/requirements.txt`

````text
# Self-Evolving Marketing OS — free and self-hosted. No paid APIs or services.

# --- core ---------------------------------------------------------------
fastapi==0.115.6
uvicorn[standard]==0.34.0
sqlalchemy==2.0.36
pydantic==2.10.4
apscheduler==3.11.0

# --- local AI and the Telegram Bot API (both reached over plain HTTP) ----
httpx==0.28.1

# --- retrieval: sentence-transformers + SQLite FTS5 or Chroma -----------
# Installed CPU-only (see Dockerfile) so the image stays reasonable. Both are
# free and run locally. If either import fails, playbooks.py falls back to
# plain SQLite FTS5, so retrieval never breaks and never needs the network.
sentence-transformers==3.3.1
chromadb==0.5.23

# --- tests --------------------------------------------------------------
pytest==8.3.4
````

### `backend/requirements-dev.txt`

````text
# Everything needed to run the full test suite, plus coverage.
# The suite runs offline on the mock provider with no keys.
-r requirements.txt
pytest-cov==6.0.0
````

### `backend/requirements-optional.txt`

````text
# Extras for the embedding path.
#
# sentence-transformers and chromadb are already in requirements.txt. This file
# only adds numpy, which the rerank step uses, and is here so a slim install can
# skip the heavier wheels entirely:
#
#   pip install -r requirements.txt --no-deps   # FTS5 only, tiny
#
# Everything here is free and runs locally.

numpy>=1.26
````

### `MODEL_SETUP.md`

````markdown
# Model configuration

Drafts are generated by a real provider. Set **one** of these in the server
environment (Vercel → Settings → Environment Variables) and redeploy.

**Works with nothing set.** The engine ships with a free, keyless provider
(`pollinations`), so a fresh deploy generates real model output immediately.
It is rate limited and lower quality than the options below — add a key for
steady throughput and better writing, and the engine prefers it automatically.

| Variable | Needed for | Where to get it |
|---|---|---|
| `GEMINI_API_KEY` | Gemini | https://aistudio.google.com/apikey — free tier |
| `GROQ_API_KEY` | Groq | https://console.groq.com/keys — free tier |
| `OPENROUTER_API_KEY` | OpenRouter | https://openrouter.ai/keys — has zero-priced models |
| `POLLINATIONS_MODEL` | Free keyless tier | optional — defaults to `openai-fast`, no account needed |
| `OLLAMA_BASE_URL` | Ollama | your own machine, e.g. `http://localhost:11434` |

Optional:

| Variable | Default | Does |
|---|---|---|
| `DEFAULT_MODEL_PROVIDER` | `gemini` | which provider answers when none is selected |
| `DEFAULT_MODEL` | provider's own default | overrides the model name |
| `GEMINI_MODEL` | `gemini-2.0-flash` | |
| `GROQ_MODEL` | `llama-3.3-70b-versatile` | |
| `OPENROUTER_MODEL` | `deepseek/deepseek-r1:free` | |
| `OLLAMA_MODEL` | `llama3.1:8b` | |
| `MODEL_TIMEOUT_MS` | `45000` | per-request timeout |
| `USE_MOCK_ENGINE` | unset | `true` re-enables the deterministic writer. **Off unless set.** |

Keys are read server-side only. Nothing is sent to the browser, and no key is
stored in the database.

## Testing each provider

`GET /api/models` reports which providers are live:

```bash
curl -s https://<your-host>/api/models | python3 -m json.tool | head -30
```

Then generate and check the provenance:

```bash
curl -s -X POST https://<your-host>/api/content \
  -H 'Content-Type: application/json' \
  -d '{"brand_id":1,"count":1,"channel":"linkedin","brief":"why aggregation beats farm-gate selling"}' \
  | python3 -c "import json,sys; p=json.load(sys.stdin)[0]; \
      print(p['generated_by'], '|', p['model_label']); print(p['body'][:200])"
```

`generated_by` is one of:

* `model` — real output, with `provider` naming which one answered
* `fallback` — no provider was reachable; `inference_error` says why, and the
  draft is the structural placeholder, clearly marked
* `mock` — `USE_MOCK_ENGINE=true` is set

### Per provider

```bash
# Gemini
GEMINI_API_KEY=... DEFAULT_MODEL_PROVIDER=gemini

# Groq
GROQ_API_KEY=gsk_... DEFAULT_MODEL_PROVIDER=groq

# OpenRouter
OPENROUTER_API_KEY=sk-or-v1-... DEFAULT_MODEL_PROVIDER=openrouter

# Ollama — must be reachable from the server, so a hosted deploy needs a tunnel
ollama serve && ollama pull llama3.1:8b
OLLAMA_BASE_URL=http://localhost:11434 DEFAULT_MODEL_PROVIDER=ollama
```

## Errors you may see

| Code | Means |
|---|---|
| `missing_api_key` | the selected provider's key is not set |
| `auth_failed` | the key was rejected, or has no credit |
| `invalid_model` | the provider does not recognise that model name |
| `rate_limited` | the provider is throttling; retryable |
| `network_failure` | unreachable or timed out; retryable |
| `empty_response` | the model replied with nothing usable |


## The model pool — discovery and assimilation

The engine does not carry a hardcoded list of models. It asks each provider
what it runs **today**, then finds out which of those actually answer.

| Step | What happens |
|---|---|
| **Poll** | `POST /api/model-pool {"action":"poll"}` queries Gemini `/models`, Groq `/models`, OpenRouter `/models` and Ollama `/api/tags`, and stores every result in `model_pool`. |
| **Probe** | `POST /api/model-pool {"action":"probe"}` sends a real prompt to each candidate and records latency, or the exact error. A model reaches `ok` only by replying. |
| **Enable / promote** | `{"action":"enable"}` puts a model in the routing order; `{"action":"promote"}` makes it first choice. |
| **Route** | Generation uses the enabled, healthy models fastest-first. If the pool is empty it falls back to `DEFAULT_MODEL_PROVIDER`. |

OpenRouter's catalogue is public, so polling works with no key at all — you
only need one to run a model. Everything is operable from **Settings →
Discovered models**.

### Additional environment variables

| Variable | Default | Purpose |
|---|---|---|
| `MODEL_MAX_ATTEMPTS` | `3` | Retries on 429/5xx before failing over |
| `PROBE_TIMEOUT_MS` | `25000` | Per-model probe ceiling |
| `DISCOVERY_TIMEOUT_MS` | `20000` | Per-provider poll ceiling |
| `POOL_TTL_MS` | `60000` | How long the routing order is cached |

A key rejected with 401/402/403 marks that provider **DOWN** and it is
skipped until reset with `POST /api/models {"reset_provider":"groq"}` — a
billing failure should not silently retry.

## Files changed

| File | Change |
|---|---|
| `api/inference.js` | **new** — the provider layer: Gemini, Groq, OpenRouter, Ollama |
| `api/content.js` | drafts now come from `composeWithModel()`; the deterministic writer is a fallback |
| `api/assistant-llm.js` | the assistant routes through the configured provider first |
| `api/model-registry.js` | `routeFor()` maps a catalogue entry to a real provider |
| `api/models.js` | reports live engine status |
| `src/pages/Studio.tsx` | shows which provider is answering |
| `src/pages/Overview.tsx` + 7 others | disclaimers replaced |

## Publishing to connected accounts

An approved post fans out to every connected account in one action. The
adapters make the real documented API call — there is no simulation path.

| Platform | Needs | Ready today? |
|---|---|---|
| Telegram | Bot token (@BotFather) + chat id | yes |
| Discord | Incoming webhook URL | yes |
| Slack | Incoming webhook URL | yes |
| Mastodon | Token from your instance (`write:statuses`) | yes |
| Webhook | Any URL — Zapier, Make, n8n, your own server | yes |
| LinkedIn | Your app's token + author URN (`w_member_social`) | needs your app |
| Facebook | Page token + page id (`pages_manage_posts`) | needs your app |
| Instagram | Meta app, Business account, and an image | needs your app |
| X | User-context OAuth 2.0 token | needs your app |

Connect them under **Connections → Connected accounts**. Credentials are
stored server-side and never returned to the browser — the list shows only a
masked shape.

**The gate holds in code.** `POST /api/publish` re-reads the post's status
from the database and refuses anything that is not `approved`, and refuses
everything while the emergency stop is engaged. Every attempt writes a row to
`publish_receipts`, failures included.

### Free tier, honestly

The keyless provider works and needs no account, but it is rate limited per
IP and occasionally returns 503. Calls to it are automatically spaced
(`FREE_TIER_PACE_MS`, default 3000). For dependable throughput add
`GEMINI_API_KEY` or `GROQ_API_KEY` — both have genuinely free tiers — and the
engine will prefer them automatically.
````

### `backend/knowledge/frameworks.md`

````markdown
# Frameworks

The twelve frameworks the planner and builder bind to. Each section is
retrievable on its own, so a role receives the one framework it needs rather
than the whole file.

## SOSTAC

Situation, Objectives, Strategy, Tactics, Action, Control. Use it to plan a
campaign end to end. Situation is where the brand actually is, read from its
last posted items and logged metrics, not from ambition. Objectives must carry
a number and a date. Strategy names the audience and the position. Tactics are
the channels and formats. Action assigns one owner per line. Control names the
one metric that decides whether it worked.

## RACE

Reach, Act, Convert, Engage. A planning spine for the full funnel. Reach is
cold attention. Act is the first meaningful interaction. Convert is the
commercial step. Engage is everything after the first purchase. Every planned
item belongs to exactly one of the four, and the mix across a month should be
deliberate rather than accidental.

## STP

Segmentation, Targeting, Positioning. Split the market on behaviour rather
than demographics where possible. Target the segment that already converts
best, not the largest one. Position against the specific alternative the buyer
is actually weighing, which is usually doing nothing.

## JTBD

Jobs To Be Done. The buyer hires the product to make progress in a situation.
Write the job as: when I am in [situation], I want to [motivation], so I can
[expected outcome]. Copy that names the situation outperforms copy that names
the feature.

## SWOT

Strengths, Weaknesses, Opportunities, Threats. Internal first two, external
last two. Only useful when each entry is specific enough to act on this
quarter. "Strong brand" is not an entry; "three named customers will give a
recorded reference" is.

## PESTLE

Political, Economic, Social, Technological, Legal, Environmental. Use it to
explain a market-wide change before blaming the creative. If every channel
declined at once, the cause is usually here or in tracking, not in the hook.

## AIDA

Attention, Interest, Desire, Action. A copy spine for cold audiences. The
attention line must survive being read alone. Interest earns the second line.
Desire makes the outcome concrete. Action states one next step, not three.

## PAS

Problem, Agitate, Solve. Strongest where the reader already feels the problem
but has not priced it. Agitate by naming the cost of the status quo in the
reader's own units of time or money, then solve in one sentence.

## BAB

Before, After, Bridge. Before is the reader's current state, in their words.
After is the state once the job is done. The bridge is the mechanism, and it
is the part most copy skips.

## AARRR

Acquisition, Activation, Retention, Referral, Revenue. Pirate metrics. Use it
for diagnosis rather than planning: find the stage where the drop-off is
largest and work there, instead of adding traffic to a leaking funnel.

## Flywheel

Attract, Engage, Delight. Momentum compounds because delighted customers feed
attraction. Remove friction before adding force: a referral programme on top
of a poor onboarding is wasted effort.

## ACCLA

Awareness, Consideration, Conversion, Loyalty, Advocacy. A five-stage funnel
map used for stage tagging and CTA selection. Every produced item carries
exactly one stage, and the call to action must match that stage: awareness
asks for attention, conversion asks for money, advocacy asks for a referral.
Asking for the sale at awareness is the most common and most expensive error.
````

### `backend/knowledge/playbooks/audience-targeting.md`

````markdown
# Audience targeting

## When CPA is high but CTR is fine

People are clicking and not buying, which usually means the spend is reaching
researchers rather than the person who signs off. Narrow to the job title that
approves the purchase and exclude the segment that only gathers information.

## Exclusions matter more than inclusions

Exclude recent converters, current customers and job applicants. Build
lookalikes from high lifetime-value buyers rather than from all converters,
which dilutes the signal with one-off discount purchases.

## Broad versus intent

Broad interest stacks produce volume and poor qualified-lead share. Split one
intent-led segment out and test it on its own before widening again.
````

### `backend/knowledge/playbooks/budget-and-bidding.md`

````markdown
# Budget and bidding

## Minimum sample before judgment

Do not judge, scale or kill a version before it has reached its minimum sample
spend. Early results are noise, and acting on them is the most common way to
kill a version that would have worked.

## Scaling a winner

Raise budget in steps of roughly twenty percent and let the version restabilise
between steps. Doubling the budget resets the learning phase and usually costs
more than it gains.

## Pacing

If average daily spend runs more than about a quarter above the approved daily
budget, pause and investigate before the overspend compounds. A pacing breach
is a guardrail event, not a performance signal.

## Bid strategy

Move from broad automated bidding to a target cost cap set at the current best
decile once there is enough conversion history to support it.
````

### `backend/knowledge/playbooks/landing-page-conversion.md`

````markdown
# Landing page conversion

## High CTR with low CVR

When clicks are healthy but conversions are not, the ad made a promise the
page did not keep. The fix is almost always message match: the headline
should repeat the winning ad hook close to word for word.

## What to change first

Rewrite the hero to name the outcome on day one instead of listing features.
Move the proof block above the fold. Cut the secondary navigation so the page
has one job. Reduce the form to the two fields you actually need and defer the
rest to follow-up.

## Form length and lead quality

Shorter forms raise conversion rate and lower lead quality. If conversion rate
rises but qualified-lead share falls, the shorter form is not automatically a
win. Judge both numbers together before promoting the version.
````

### `backend/knowledge/playbooks/measurement-and-tracking.md`

````markdown
# Measurement and tracking

## Never evolve on broken tracking

Platform-reported conversions are a claim, not a fact. Reconcile them against
the CRM or payment record before drawing any conclusion. A variance above
roughly a quarter means the measurement is broken and the version must not be
mutated until it is fixed.

## All channels declining at once

When every channel drops together the cause is rarely the creative. Check the
tag, the site, a payment outage, seasonality and anything external before
proposing a mutation.

## Revenue down with traffic stable

Look at average order value, product mix, the checkout flow and retention
before touching acquisition. The acquisition side is working; the problem is
behind it.

## Attribution windows

Keep the window fixed for the whole life of a test. Changing it mid-test makes
the before and after numbers incomparable.
````

### `backend/knowledge/playbooks/offer-design.md`

````markdown
# Offer design

## Leads but no sales

If leads arrive and revenue does not, the offer is attracting the wrong
commitment level. Add a qualification step so the incentive only reaches fit
buyers, or replace the discount with a lower-friction first step at full
price.

## Discounts buy the wrong customer

First-order discounts reliably raise conversion rate and reliably lower
retention. Measure repeat rate at sixty days before deciding a discount offer
has won.

## Bundling

Bundle the two items that already co-occur in orders rather than cutting
price. It raises average order value without training buyers to wait for the
next promotion.
````

### `backend/knowledge/playbooks/paid-social-hooks.md`

````markdown
# Paid social hooks

The hook decides whether anything else in the ad is read. Most underperforming
paid social sets fail here, not in targeting.

## Diagnosing a low CTR

A click-through rate under one percent on a cold audience usually means the
first line describes what you built rather than what the reader gets back.
Before touching targeting, rewrite the opening and hold everything else
constant so the result is attributable.

## Hooks that tend to work

Open on the cost of the status quo stated as a figure the reader already
recognises. Name the exact moment the problem shows up in their week. Quote a
customer sentence verbatim and unpack what it implies. State the common advice
and then the condition under which it fails.

## Creative fatigue

When CTR decays steadily over two weeks at a stable audience size, the
audience has seen the creative too often. Rotate the hook, not the offer.
````


---

# Part 11. Project source manifest

The complete source code is not embedded in this file because it is about 47,000 lines and is not a document. The archive is the source of truth. Every file's SHA-256 is listed below so any copy can be verified.

Archive: 3b11d74a-biko_markets_gitfull_file.zip
SHA-256: 13ec2011bda55c6d3a72614e1c1eec567157d5d68e1bf782efda150c1d8a2b87
Files: 198

````text
0008536949a5bf48b3feb949ef665e1ad697d88844a3ac434aeb9eb5f6c2661d  agon-agent_2-bfdef05c/api/analytics-webhook.js
013fe174e2e67b8ca810cc24692f975eaa5fd8f476a076c17769775f2f3ed561  agon-agent_2-bfdef05c/src/App.tsx
0159842a6cc17bdeb28013049cfb422dd989da6aa220285df73b87e093a1e077  agon-agent_2-bfdef05c/backend/Dockerfile
01c4edf39ddc5256cfdcbfd4710af839b6d8007ddbfaf906a7fc1428f678dbde  agon-agent_2-bfdef05c/backend/tests/test_evolution.py
01e71466021eaf8a2e19660ad836c240255a080ad4f0b49997827d3bbef44c71  agon-agent_2-bfdef05c/backend/tests/test_swot.py
027e7265257f0991dfa3cf19ef39dcc356fbce0f0d9279d8bbae70199b35994f  agon-agent_2-bfdef05c/src/pages/Schedules.tsx
030216546868c4fe7e14a23de1c043e5cc4b9a22b31be0975480dadd19c5fc38  agon-agent_2-bfdef05c/backend/app/integrations.py
049c63a624b35602059ec0c621c8ab2ed48a9ec7ebc538c69f9bbff7f581069c  agon-agent_2-bfdef05c/backend/app/visuals.py
05319189e5d15f7343cc298fe80f92c93990d249559f8707b243226af51783e4  agon-agent_2-bfdef05c/src/pages/Metrics.tsx
059d70b60e5238e87b099c6c80d53cde34f94bb593ab6b5effaa9c752e2332a7  agon-agent_2-bfdef05c/backend/app/coordinator.py
074798b8786cda99ffdb52ff40a79211bc05287cd13d0ff40d9bf288fdec898c  agon-agent_2-bfdef05c/docker-compose.yml
087a1e35dd7c886f57fec7c6c0684645dc369d2875bfb39e5a176633883a4b43  agon-agent_2-bfdef05c/api/inbox.js
08cfe7ef279404360c9da1a999c28c2f0511cce335b1d1ebf3fc9aaf9b68cc89  agon-agent_2-bfdef05c/api/settings.js
0922cc534d9275407553ddfd77e6a87b1c9e8faa9fd671ea968900b473b3e32e  agon-agent_2-bfdef05c/backend/tests/test_schemas.py
0a715af5e10f9bfa4194577fad3581f7489f66527a6a2f0b517a421e08994353  agon-agent_2-bfdef05c/api/day-plans.js
0cd07687bf8080910a4e27ed21ebdeb7d737eeecd42e7aed77313fcecea63d9f  agon-agent_2-bfdef05c/api/overview.js
0cfcc432fef3f2272ac969008a313bac6fee8b008bb048c7956df57d80019f2b  agon-agent_2-bfdef05c/api/my-models.js
0d0c7fb68057a2ab1871a8eb025c2eb33b3996491cc23d7a0a9ba2b8e8558d48  agon-agent_2-bfdef05c/backend/app/content_api.py
0ed7e6e7f83649f33cbb9c9382f731d48a6226078ac2fbe69a9469dd98a2ed6e  agon-agent_2-bfdef05c/backend/app/qa.py
0eeb4d8887dfabe69b8ca1af98bb7c97118aa2e7aaab958e047601dc82e8e166  agon-agent_2-bfdef05c/src/components/MyModels.tsx
0f53246d1a1b54b3f8ef1dec49d050c4065c19f5805ece72ab97795748106255  agon-agent_2-bfdef05c/tsconfig.app.json
127d828f5575bee8d0bd96fd4d6252f8889da245ab7e48ae7508567514b8ffaf  agon-agent_2-bfdef05c/api/assistant.js
13d15d12b426b6825c1b6a493d0dcc315839fdc9cbe87e52d68d45d964c28db8  agon-agent_2-bfdef05c/backend/tests/test_experiments.py
15d5b0bc0d4ccb9f079d0349604e2f24adfd5b53a9bbb48cb92157c50e802040  agon-agent_2-bfdef05c/api/discovery.js
163f8f2e9ac11415d314f6dfeed89858dd2e0e5589942e46c20ab63afaf2b870  agon-agent_2-bfdef05c/backend/tests/test_system_map.py
1656ffe509b99b65be08989a47de6269a7cd622f73e79fc5e333280c960c73cf  agon-agent_2-bfdef05c/api/model-pool.js
1693b6172e07bb461543ed2b46bebfdafc926d3e3761af7d1751002da2b13e16  agon-agent_2-bfdef05c/backend/tests/test_race.py
1bbc505dc14bddea14b2eafd340f4aadc841994a1fa6b4e76047ef2aae823677  agon-agent_2-bfdef05c/api/drafts.js
1c71dd366bbc85ee8506c56b0431becf3a9256df5ea929b1df7495fa00aa1239  agon-agent_2-bfdef05c/backend/tests/test_content_studio.py
1fde2d31b648e0f936409029a6e2c1b18f173db318b5cd2d2ab5b3d8bb637f5d  agon-agent_2-bfdef05c/src/index.css
20dd5374711181a023233cb8ab35d772d948e4e3c9d3f38817acb91daad73b56  agon-agent_2-bfdef05c/src/pages/Library.tsx
219f76aa2037ba282ceca6fc7bd4a67773721155fe34de2dfc7fa99f467a8c6f  agon-agent_2-bfdef05c/backend/tests/test_database.py
25da5304f992f650c6410af36c008e1dfda60a873c54bfc44c12bfa2f78e6cf8  agon-agent_2-bfdef05c/backend/app/llm.py
275036307f8054a039b9a0835876b1332c4e3b649c327f8cf6783ebcbaf7ad74  agon-agent_2-bfdef05c/backend/app/__init__.py
2750c4e59e079cec9830390bd48a7d49b784d6b20e11024682a26b1e38ba2bed  agon-agent_2-bfdef05c/backend/tests/test_web_research.py
278b533edd43bafe3a864763cf4e00f1c89626c86681c56152c87255c08a049c  agon-agent_2-bfdef05c/api/publishers.js
2a6e6d62f289d2cdd98277738b84edf179235f0af9c8710e3d33a14f16c51a5e  agon-agent_2-bfdef05c/api/engine.js
2df1c59cf8b659bf1ec256136179c002e8f68ad4d893f4b90fb24e585bcee67c  agon-agent_2-bfdef05c/src/pages/Settings.tsx
2e3c02eeb7ca22fb125df6845bdccdb3731f9b8ccea676346cf8db092f027c0b  agon-agent_2-bfdef05c/api/day-plan.js
3157886388dd462cb5f71903f65b21dde98560719858b8e69c5edf0b957b748d  agon-agent_2-bfdef05c/backend/tests/test_api.py
321dc26ecf49c63d22418d70f546880790fcaf22b9c126f3850aeaf9fc31bd49  agon-agent_2-bfdef05c/src/lib/theme.ts
3271bb67da8b977c0849f81d469d12e834a3ddfaf6a49cdf49993783e10afd06  agon-agent_2-bfdef05c/src/lib/api.ts
33ba6abe837f9006d14e10a3a1b991ae545e66a00f3ade1cde009ad7bfc68aa4  agon-agent_2-bfdef05c/api/inference.js
3442786f6a543f33e5a20867cf8cf10e5366aad8919f70d0fcc59465fb951a32  agon-agent_2-bfdef05c/backend/requirements.txt
34f5f7fdf289250d9f1a14d444f4ac02ae50fb5f26d2128e72cddd13debc163c  agon-agent_2-bfdef05c/api/topic.js
3554b564a2e94e7bcbced242d8a297355cb82e6bfc33074ae5edec234eba821e  agon-agent_2-bfdef05c/api/assistant-llm.js
35ef61ed53b323ae94a16a8ec659b3d0af3880698791133f23b084085ab1c2e5  agon-agent_2-bfdef05c/src/assets/react.svg
35ef883f2623dcf891eaa506c905ae435bf860102133f8e0a9180cbeff14fd56  agon-agent_2-bfdef05c/api/analytics-lib.js
373926da43d54c29a9debee0c9b879520632267454e280f0fbb7c5a98c9bc531  agon-agent_2-bfdef05c/backend/app/funnel_service.py
37668bbde48b0c8a9b15276652bf0f03841703dc5165ab32339f86b47bcd641e  agon-agent_2-bfdef05c/src/components/DayPlan.tsx
38aea93deb9eb1bade9f4c1a1f524865dca6de7cd16e05608d64ad3201eb0687  agon-agent_2-bfdef05c/api/calendar-generate.js
39a34726fb7c8b50d83b0dcdd54b7b144a8ef5518b82fbecd521cb9cc4f28ce6  agon-agent_2-bfdef05c/backend/knowledge/playbooks/paid-social-hooks.md
39a3b28e477087018ce574eb3da1fb6b4bca4b18592a326cbcdc0a7bc38fcee5  agon-agent_2-bfdef05c/api/social-callback.js
3c509cd5247b57d4030d8a77475e4fb5b8388ef4f35291b506ec0e1a864351bf  agon-agent_2-bfdef05c/backend/app/content_models.py
3f858dad9cf9eba38f935c644cdd6d661fda97ba45454438a187d334abe63e79  agon-agent_2-bfdef05c/backend/tests/test_telegram.py
412e2cec791007ca3dc281fa8b752478c05261fdbc2727ee2024a970d16dd89f  agon-agent_2-bfdef05c/backend/app/server.py
42166bba524f38e1eca4be2d2160e3ec8f23e240500ca83b032277bf9009cdfb  agon-agent_2-bfdef05c/package-lock.json
424a015ac02c6ad5bf79596d188f2730a0accd5cc60fd4acff9f962b0e8b8b05  agon-agent_2-bfdef05c/backend/app/playbooks.py
4262decfeae4b223f191f41753973e02534a24339135ca93b70654e4a01add85  agon-agent_2-bfdef05c/backend/tests/test_kpi_tree.py
4330648069a6c0d86995340c2d7b9cd5164de3d0da29e002e2a72b54e952cde1  agon-agent_2-bfdef05c/src/components/TelegramConnect.tsx
44b9894cab32623702fab54d61119c65d7e82de8c296a0070dc0fc54019a0c93  agon-agent_2-bfdef05c/src/pages/Evolution.tsx
46d118d32553e486789f67c209a9f0393ecbefce06e6ad52567fbab260ac48a8  agon-agent_2-bfdef05c/backend/requirements-optional.txt
46dec90ffb4bc50d6ef0d9ba7863c2d4a3470507a827c8cc7aa2102a9b95b4e2  agon-agent_2-bfdef05c/backend/app/security.py
47a7bfa655edd215dfdf559abf4cc0b9c29a3a6e16fd7eb4e75e9111289b6f21  agon-agent_2-bfdef05c/api/models.js
483713ac404fdd7d5f6a253851a4d0a105629c6e6f9670ec21547b9edc60af89  agon-agent_2-bfdef05c/api/schedules.js
48d8f06b91a3b6ccdf7fd3b19b8e32d0a8f520d1902947ad18afdbf1128181a5  agon-agent_2-bfdef05c/backend/app/evaluation.py
48fd75653f0f81ad9bdfabab23c426870f17a343c5b4fb8aed1d8f8a0b69159a  agon-agent_2-bfdef05c/vercel.json
492d88ed329b2065204dc465005e0360b6524927f32dcbd7fb2ad92c3d27f413  agon-agent_2-bfdef05c/public/favicon.svg
4a748afd443918bb16591c834c401dae33e87861ab5dbad0811c3a3b4a9214fb  agon-agent_2-bfdef05c/public/vite.svg
4c5dd9047a3e7d2d62e1a03941574d9e2ed63d10335fe585988cf9182f79f8ea  agon-agent_2-bfdef05c/backend/.dockerignore
4efe97b16d1200fac0eaf07aa00930a8668b1f96a0be1891ace8c1e712ff0ccb  agon-agent_2-bfdef05c/eslint.config.js
50153fad75fc8bfb60e2be1f53c18e49bac405aea965453d90905e2a6a7d42d4  agon-agent_2-bfdef05c/api/content.js
510b09d670138a2ac852e7036fb65d1c2fff6ba4f76bd7165adcaac92aa52521  agon-agent_2-bfdef05c/backend/tests/test_evaluation.py
517938c513600841464d4e369d9075c991f4e9a6fc8a93ba063c23e308f284a0  agon-agent_2-bfdef05c/backend/app/frameworks.py
51a829d9823d1c1692ff5e8a2f9410a616996a98b4e82e70d97a1ff3787da193  agon-agent_2-bfdef05c/backend/app/marketing_models.py
5300f1db64bb57497084834cbeb4f68458d08b7d07811e87c13db3f20a2fa78f  agon-agent_2-bfdef05c/backend/app/telegram_bot.py
57bb54a16309a97aed99357e44004deaf452b8deb4617a336e1948df412f2355  agon-agent_2-bfdef05c/api/learn-lib.js
586840c2650e0ca8f189c9cde56821b347f11059f53d1ee6380743588f6e5f7f  agon-agent_2-bfdef05c/backend/requirements-dev.txt
58cb13871c2d131e6b35e282e2d0c58b206daac826617f7d72e8958db5ade1e7  agon-agent_2-bfdef05c/src/components/ui.tsx
5bfe971849cdd40c447906fa8d18dadbc54ea1d511e7f340dcaae3d943f045d3  agon-agent_2-bfdef05c/src/state/workspace.tsx
61f2466d871214004dc427e55cbae64af789de250201462e7a3ab2ff1e497e1f  agon-agent_2-bfdef05c/api/metrics.js
6abe13572ef51c1d0d79e6a7b9401d49a78c7a2d0a45288791555db85947354b  agon-agent_2-bfdef05c/backend/tests/test_playbooks.py
6e9e5807fcbd48b75a96db5cbef36c996262196be42e6d4760dc86babbe61ad2  agon-agent_2-bfdef05c/src/main.tsx
70ab118794e28b56d6ab7d2852a018372fb05b1fe8c5f7a5107e78ce9d032e46  agon-agent_2-bfdef05c/api/telegram-ui.js
73e9dea7b41b067044e6d47c974829fb88a6c9da3c90b4bcfd62020dacfbc579  agon-agent_2-bfdef05c/api/angles.js
7515fb023da6a532385da1a4f1bb5ee7edc3bcfc9967c4151d49377a2acf09ed  agon-agent_2-bfdef05c/src/components/ModelPool.tsx
770b4140bbb581e2dfd9ea9946ffc9c75a1d86ba7d2db5f77c83e37cbdf9d808  agon-agent_2-bfdef05c/tsconfig.json
77463ee9c84feea878a8a0051b0d288ac593b6d4e5c83361f68b347969a2c2be  agon-agent_2-bfdef05c/src/pages/Chat.tsx
7839399b516983712afb79f9bffb0106542f4b4ed3beab356d855cc3302fa9cf  agon-agent_2-bfdef05c/backend/tests/test_attribution.py
791d446c729a4a6eadb8ad1279e363f018aa3c4b354e1fcaee83b70b1b0c620c  agon-agent_2-bfdef05c/src/pages/Control.tsx
797877b6b44f5159186d03165afb0b27d830eb657d51fe45710d36ebfc3212dc  agon-agent_2-bfdef05c/api/analytics.js
7986f95aa946bab43fa4b2701e99024e448c1c246aa6a85d98baaa8f4f0a26b7  agon-agent_2-bfdef05c/backend/app/content_service.py
7ab93774c278dc6b80d361097afa87b9cec976a7d35a4487d03544fe4dada5e2  agon-agent_2-bfdef05c/api/upload.js
7c0eea974231fd0b64ab37a812fbfe8e54bb17aecc30326e901e5b343ba6f894  agon-agent_2-bfdef05c/backend/tests/test_llm.py
7dea0bdd805bec165e49300f579bae41b6a0386cb77b324d746223d3d5533be7  agon-agent_2-bfdef05c/api/playbooks.js
7ee68d3e3b3ecb984a319c081f78260e13dc55986fb3087039b81d8861db8abe  agon-agent_2-bfdef05c/backend/tests/test_models.py
82c1ace7bc527d6feff9d032fb3764c4b695f37fb47f081d199dc7bb8f24eccf  agon-agent_2-bfdef05c/backend/tests/test_aarrr.py
82e54cd4fa5459f29eddfdbbab572863dacdf98248f052c45e7d653e5d36d792  agon-agent_2-bfdef05c/backend/app/content.py
87282ef1b0803cb6f9904de9549c195204abb8df289a67df7fc795db1533bd3e  agon-agent_2-bfdef05c/backend/tests/test_sostac.py
880a186aff6eed5833712a09a836cc1194a09389fecc5db58fef7f80301e9251  agon-agent_2-bfdef05c/api/audit.js
88319e23e55c4a2eefc853584922a8392e3ec2ac269eaa11995e8d122d3e8715  agon-agent_2-bfdef05c/src/pages/Inbox.tsx
896a9fa1b73a029a2ade48f8b4786dd256e5e32be938fc7828f2a068d3c51fa7  agon-agent_2-bfdef05c/api/chat.js
896ccafa1be2df77419e014fe02c54c45e566547405bef384213f4cb6c951a73  agon-agent_2-bfdef05c/src/pages/Brands.tsx
8c42d1386d8bb55a7061fdb7e3ec742ba8f025a4ba2f79a5f1a7d815e69cd36e  agon-agent_2-bfdef05c/backend/app/config.py
8f0e8137c3a45128cce18ab18f8da26ecb3826b9ea401210a4f4f10520391df9  agon-agent_2-bfdef05c/backend/app/core.py
908288a936694e68fbe2bb8cd443a368e603ea9def076027e18dee6a05689b1c  agon-agent_2-bfdef05c/api/evolution-lib.js
9109f49b84b661b916b5359aeefca45731d9a688948652fac1d6fb1e7170415f  agon-agent_2-bfdef05c/api/qa.js
92e2b33a4b6ba577a6cdc9711f5c5aaa431aad36994af0a66a7df4f8f6ee77a5  agon-agent_2-bfdef05c/src/pages/Learning.tsx
93b8989b25fd68bfbe65ecb17367bb8d05865a0c64215ed982b0664dd58ad6b4  agon-agent_2-bfdef05c/backend/app/roles.py
946302d7fc8df744e6fa731209fbbfa79d746f83d01d521fb7202e0d2b7b9178  agon-agent_2-bfdef05c/src/pages/Calendar.tsx
9937ba2ee5ed7887ec0951d3a082f3e50bfec1c429e1842f91acee11d8f6ae54  agon-agent_2-bfdef05c/backend/app/ops.py
9b9c90f3ad1b1dbf8c1c382a48887a6ab214a14e7bfbdd16b69c387aa6662753  agon-agent_2-bfdef05c/backend/app/web.py
9db105166856876278e28206906dde60a1f063d142af80cc701cc5438931720f  agon-agent_2-bfdef05c/backend/knowledge/playbooks/budget-and-bidding.md
9dba27e1558db8bc16e1bd3405d70000d85ceab2e9e6ff9bf5655e2211124cdd  agon-agent_2-bfdef05c/api/strategies.js
9fc835f66c514a68a03a66a26aa29465c409630d1783ea5e9a6fde281e8bab49  agon-agent_2-bfdef05c/api/versions.js
a10f8c5b5eab7abbf7228b1733b35613243679de1365a54004c4e355134e6a19  agon-agent_2-bfdef05c/api/brands.js
a1b0deaedd883d21f6465d269daeaf088c623829a197911792fb14089ae1592b  agon-agent_2-bfdef05c/api/brand-kit.js
a1b8ba6adc7adc1d6b7df6271ab0f3a849f0967354b451271b803067b0370bb7  agon-agent_2-bfdef05c/backend/tests/test_jtbd.py
a2a3dace64a6d1d60fa19fe09148aee629d90a64af72c0990d8980f8a6c6f369  agon-agent_2-bfdef05c/backend/app/governance.py
a422e6e5f2152a6dbd11c941a7195d822ea3aeb75422b233a55ba1e0786ea29d  agon-agent_2-bfdef05c/src/components/PublishTargets.tsx
a450388e58361f24e145095d0adc93727470bab120467b8086c937516b62c276  agon-agent_2-bfdef05c/backend/app/schemas.py
a457f2999525f574369e50c06918651ca712bbb1ff2367dc61960b641389adff  agon-agent_2-bfdef05c/backend/app/scheduler.py
a4684ac9493f182922492da5e8211584dd81edb3b3dcded5bae050c4c3324cdb  agon-agent_2-bfdef05c/src/pages/Studio.tsx
a6081575f7b0235642412c8b3036b65152920870a7f1317fa8ad01f14ef0d982  agon-agent_2-bfdef05c/backend/app/evolve.py
a6b9a16d97fbb8d171389519b444195c8b93a7149c78c4f88bf2c2d5fdbdfb2e  agon-agent_2-bfdef05c/backend/app/seed.py
a82a74f6263801aa41284dc1066c4f939fef3ed0c59b733d07b3deabe383cfa5  agon-agent_2-bfdef05c/backend/app/framework_api.py
a97458e1ce0f63c51b99cfb19c68dad0f056aa32238855d71af69f197b07d3a1  agon-agent_2-bfdef05c/backend/README.md
aa4b51fe049734bf0835e8ef025b15ff5c22c4c033c1bb6bed8aa954d3763c85  agon-agent_2-bfdef05c/.vite-source-tags.js
aac35c9a4adc72949d568134a10158290585102f53ebc5641ceb761dabc31764  agon-agent_2-bfdef05c/src/components/Shell.tsx
ae15c8521fbc33182690a49e8c6e6111212b13932c7666da13f9865a55aff947  agon-agent_2-bfdef05c/backend/app/ops_api.py
ae451049cf76b364a5999b353cc5d0408f22eb187a338f0e0984cd636afb9bca  agon-agent_2-bfdef05c/backend/.env.example
b01a56321b8d172a28e3d125f47e9809eb7aa653397be766169e872d356ae2d4  agon-agent_2-bfdef05c/backend/knowledge/frameworks.md
b060df26340ce3c8c2c79c24f2687d9f849f3caceab2acef7fa500cdf5f642fc  agon-agent_2-bfdef05c/backend/tests/test_hardening.py
b1761cc9db71b3a3290fc7b72301c5e9c0660a9666260c5d5b3f159c68abbf17  agon-agent_2-bfdef05c/backend/app/generators.py
b1aca58f771ff35bb9ddb03e3f7de940a05b1184979ba2818015b695497d9ca8  agon-agent_2-bfdef05c/index.html
b3c72da0a7d6198a3d389294bdd7b65beda33cb516032f3d41f335a6854d888f  agon-agent_2-bfdef05c/backend/app/registry.py
b4e549e2347ac40ea78eb6cf681b60f2ba130f25438c0390d2616ea6c8507a3c  agon-agent_2-bfdef05c/backend/tests/test_scheduler.py
b4f5e0ba43bca9dbfef63dd04a1aebb5952accfd32ceb9dd74b735de0c05773f  agon-agent_2-bfdef05c/backend/tests/conftest.py
b7eac1d7960cb7f3e0e93713689d5d085d328ed3da753934dd65c9d5a3a5e62a  agon-agent_2-bfdef05c/api/db-wake.js
ba967ed6c21f136665c5c72d9949d6f595b57b22121ed107de299ca872412dd0  agon-agent_2-bfdef05c/backend/app/db.py
bb14c51acf19e65f387d3524c3286232dceb4035d4af184d43049dfbe7c34e58  agon-agent_2-bfdef05c/api/db-client.js
bb6b0f57a39b90383bee090922a55f9ceca38637e7ff1aa71339107923eb4a58  agon-agent_2-bfdef05c/api/telegram-config.js
bbec98ba33a3c8eaab33e574e632c32235c7e452294f3b6bd2fcc35379449a6a  agon-agent_2-bfdef05c/src/pages/Overview.tsx
bc10339a31fa64f60a6ae95e7b3a059155e032d453c074314f77ef92bd7a9412  agon-agent_2-bfdef05c/api/intelligence.js
bc9804f302aefff758b3ae42f0576339951e9fbbcb5d65eb6f684192521f6ca0  agon-agent_2-bfdef05c/api/publish.js
be6c1fe61ef9b20123683a99ac7d69e64980bbf859f8585c2ffc224772bea425  agon-agent_2-bfdef05c/backend/app/team_models.py
bfc9652054c3c8fed67aad06cd8cd61ca80dcda0315646d2190ab99f48bbc50d  agon-agent_2-bfdef05c/src/pages/Strategy.tsx
c086a0d9679e6104550d0679eab61cb0848b6197e068efa416f6929b8a5bc5c5  agon-agent_2-bfdef05c/backend/app/content_service_studio.py
c1c0186bfe53b3a04a799e967cccebb2023d2e5aaadc631510f97136f785ec5d  agon-agent_2-bfdef05c/backend/pyproject.toml
c3dd0fb522feba3596713f51b95bd53d781d845d24aedbfa2ac093d8b39c5120  agon-agent_2-bfdef05c/tsconfig.node.json
c4cfd4616f22640fd58b71b54cfdb93e0192cee2c40beb5b355fdcae374d6530  agon-agent_2-bfdef05c/src/components/AnalyticsIngest.tsx
c8e6509a8e12e99115ec1b1028288716fc3777a1d26ece227a8c3896d376a352  agon-agent_2-bfdef05c/backend/app/imports.py
cb0bed07cbfc6f4a3dcdb16ab1699968f4e709db7a8e1df9013809ec22499599  agon-agent_2-bfdef05c/backend/app/audience.py
cc96124dcd9e375ea8fb469c78157535e96c5a2ae619cb0f4dc772516fe4d6f8  agon-agent_2-bfdef05c/backend/app/chain.py
cfa0b7e3d39c981abde553ee6f1de316250cf852443cdcbdf8e2b52516bd3a7f  agon-agent_2-bfdef05c/api/model-registry.js
cfc67cff51b1e4f5258df09593c43470e361f6e0dece1a1375072c58dadcdb83  agon-agent_2-bfdef05c/api/telegram-webhook.js
d1df4987f5a161a494c41eafc626b38f33f937d9ffc152b0104a9ccd7649d833  agon-agent_2-bfdef05c/api/db-maintenance.js
d4b5a20367cbeebe7f82895b468c8360f957144804a7194070094ef87534e1ec  agon-agent_2-bfdef05c/api/social.js
d4e0898e180420a56246103846d535092111bbf0e86b76dd629881f9c85cb304  agon-agent_2-bfdef05c/api/memory.js
d50eec0b4b22245e63009ede1be8a98415e581f86890039a859fa5eea867461b  agon-agent_2-bfdef05c/backend/app/evolution.py
d53b49611f78d228b11b5a60bd674fc0c4c2ac21f834316dd853740be7c2db79  agon-agent_2-bfdef05c/backend/app/enhancements.py
d5f97fbe09c9227abc2525f6ca9ee7d1df5405192bb2e207e2019268a64b7f8f  agon-agent_2-bfdef05c/backend/app/strategy_service.py
d7f0b8f0c0e77cd43bedbcfb17ae3faeacb8b794054d2e8511635bc381a7242a  agon-agent_2-bfdef05c/MODEL_SETUP.md
d9abb45c7a48e2ac7a635964763b51edc0be9cdff4d42651824d3ab0af16bc48  agon-agent_2-bfdef05c/backend/tests/test_content.py
da0896c8d5e99a9b3dd9be1bd1f1d0e122bff5901ad2021936d11f557b4fb6b2  agon-agent_2-bfdef05c/api/learn.js
dacca6f675a9a8ed7b6273fa6202ba292f99e6aca9125bf94ef8518fd80b407c  agon-agent_2-bfdef05c/backend/app/main.py
db13a9a23561ed49efeae689291a8f97ae61e9a9fa54fd79708c127a0f4a40e7  agon-agent_2-bfdef05c/api/agent.js
db559163833437cf5a81daa3f70c2fdb7959b2b81ce6c29cfb372cb850074e0d  agon-agent_2-bfdef05c/package.json
dc9d4af0c9e47ffdf7ef898e36885568e7d8b5b8343dda79736995e7013a5186  agon-agent_2-bfdef05c/backend/app/models.py
de0549a0d9aa7c7ee9921c427d2a8a888bd119460251f23da82a5aef905ae0d0  agon-agent_2-bfdef05c/api/assistant-lib.js
df61ac59cd9a26a7216d828fee6dd55edfeb2f3874fef12b8a4f31b5c83fc0f2  agon-agent_2-bfdef05c/backend/app/backup.py
e04c88184b47145b9b7f37a83e7cbca25cfa20e725c8544b031124f272f8e18d  agon-agent_2-bfdef05c/src/components/FloatingAssistant.tsx
e1d7166b4cfbca0d4d0d5bac6b357035148772d8314a65c34246a73c63973e7b  agon-agent_2-bfdef05c/backend/app/api.py
e2ec732dc1180a4f77040f84862e23237632a7cca75c8ec8f4f506a5667b23fc  agon-agent_2-bfdef05c/backend/knowledge/playbooks/measurement-and-tracking.md
e386b82270a91440de1649aed982a88a2bbcbe20a24c20a0efcd82afb78f5f7f  agon-agent_2-bfdef05c/backend/knowledge/playbooks/audience-targeting.md
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  agon-agent_2-bfdef05c/src/App.css
e3b88cae20e528fb321aa8b0774d440cd6ef009a8f6f4be9f7a93688198b15fa  agon-agent_2-bfdef05c/api/calendar.js
e4041e103d06a62e814ebd1d9d1a978a124d1ea529aaf311918347cfca3d2f3d  agon-agent_2-bfdef05c/backend/app/retention_service.py
e80402eb80a1e9820427bb7f0706938ffd38c32cbb45e3ece294a9610d830052  agon-agent_2-bfdef05c/backend/knowledge/playbooks/landing-page-conversion.md
ea0365f9e26e605a01eab3e9000eef79a61da99dbf4c47793c70ef4b694124ac  agon-agent_2-bfdef05c/src/pages/Blueprint.tsx
eac98ef734107762248b7e12997d9be05e6491aced1aa19eac722fd6f90c4d82  agon-agent_2-bfdef05c/api/brand-context.js
eb595310d6d2f88605196198e43d3ede78e5822b30db578493a5990f3a6b14d6  agon-agent_2-bfdef05c/.gitignore
eb5fc4da7e2750c39ac58dfbf3e0124401aa7645da5bf1debc3a0753d2e0ef35  agon-agent_2-bfdef05c/api/jobs.js
ec9896e170c921dfd6cc64e7b9c37072c770217ca2d23f0f019ac7c1462e5a0a  agon-agent_2-bfdef05c/backend/app/static/index.html
ee6ec1e8882cbe524f8f7e2ffee6806913d824ac9624153420a77d9a16d0496d  agon-agent_2-bfdef05c/src/pages/Connections.tsx
f052da807741d3a61dfa637b87ca113158d1dab0b7f81e7d376bc5e4bdd00572  agon-agent_2-bfdef05c/backend/knowledge/playbooks/offer-design.md
f084dc3ba3903bea67f6caf7f9506229eb584e2bcee0c190c3abd1b54198fb2f  agon-agent_2-bfdef05c/backend/tests/test_stp.py
f26fb23fa112fd437d2893b20f00ff8ab71a5623a13298baca008d7f307aa683  agon-agent_2-bfdef05c/backend/app/experiments.py
f46df45c0caf480e8e1615262294b07a847cd818191190d4c7f1381c81368f95  agon-agent_2-bfdef05c/backend/tests/test_aida.py
f49abb62a316ba56cc1c4f2c40c5908c8fca98dfe36c5784e0b77e1ba0e11f2c  agon-agent_2-bfdef05c/backend/app/analytics.py
f58b5b17f83db63c09a9f2c059ec435ac8a3feb66f9337391ed5f3f62cff4e63  agon-agent_2-bfdef05c/README.md
f69601c5f72624bfdc9a06c1cd1ac3c1dade709f81433575bf57d1194719852a  agon-agent_2-bfdef05c/vite.config.ts
fc026151becacf9b07735bc7ab46de5fdd5c414f39350e612fc67ba93be2d695  agon-agent_2-bfdef05c/backend/tests/test_pestle.py
fc7e559a149f9ca3ba2961b1e52b4fa6db89c5992d0fbba39ac8acca74dfe2d9  agon-agent_2-bfdef05c/api/scrape.js
fc87a9445b3b39abef4d7ff629ef7879e02a5e60694e7d6ba70bb627451eb954  agon-agent_2-bfdef05c/api/schedule.js
fd22cfce1b32b628f203ac4ad2f60925f80b400a1232467f627c4637527cc381  agon-agent_2-bfdef05c/src/pages/Queue.tsx
fd94a4c8f870af4bf2ad72acf927a0e155c0481465edb840d06842cfa6ac5196  agon-agent_2-bfdef05c/backend/app/content_studio.py
ff830d2e260d6a366c66649e439b9b3f46a013144e257490ab10282889ff85ab  agon-agent_2-bfdef05c/src/pages/Memory.tsx
````


---

## End of file

Reading this file again is the fastest way to confirm what was decided, what was built, and what was never run.
