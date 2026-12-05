# MASTER PROMPT — BIKO OS: ROLLIN ENGINE + DESIGN ARENA PLATFORM + BRAIN + CONNECTIONS

You are extending an existing product, **Biko OS**. Do not rebuild it. Do not create a new project. Inspect the existing repository first, preserve working code, and wire everything already present into one continuously running autonomous engine, then add three first-class modules: **Design Arena** (full platform, not a voting widget), **Brain** (the OS's cognitive core that talks to the owner), and **Connections & Identity Manager**.

This is a production implementation assignment. Not a prototype, mockup, demo, shell, or template.

---

## PART 0 — HARD RULES (non-negotiable)

- Do not create a new project that ignores the existing source code.
- Do not use mock data, stub handlers, fake integrations, placeholder functions, or TODOs in critical paths.
- Do not mark a task complete because an AI response was generated. Completion requires the task's acceptance criteria to pass.
- Do not claim a service is integrated because a connector file exists.
- Do not fake a successful operation. If something cannot run, stop and report the exact blocker and the setup required.
- Do not capture, replay, or automate third-party logins where the provider's ToS prohibits it. Use official APIs. Where no API exists, use the in-OS browser pane and let the user drive.
- Preserve compatible working functionality. Change only what the engine and new modules require.
- Every claim of completion must be backed by raw command output from a clean environment.
- Phase 0 must include a reconciliation pass: study the live Design Arena product (designarena.ai / Intelligence) and confirm the feature surface in Part 2 matches or exceeds it. Report any gap you find before building.

---

## PART 1 — THE ROLLIN ENGINE

Take all existing files, modules, and already set-up structures and wire them into one continuous operational loop. The engine must run end-to-end without manual intervention.

**The loop:**
intake → extraction → brand selection → context retrieval → task generation → agent execution → validation → approval → external action → verification → persistence → audit → next cycle.

**Requirements:**

1. **Central orchestrator**
   - Load brand → check dependencies → retrieve context → select agent → select tools → execute → validate → request approval → execute external action → verify → save deliverable → update task.
   - Support retries, timeouts, error handling, idempotency, and audit logs.

2. **Persistent task state machine**
   - States: Queued → Ready → Running → Draft Ready → Awaiting Approval → Executing → Verifying → Completed.
   - Also: Blocked, Failed, Rejected, Cancelled, Retry.
   - Every transition written to the audit log with actor, timestamp, and reason.

3. **Task queue and workers**
   - Database-backed queue.
   - Background workers for long-running jobs.
   - Scheduled jobs (cron) for daily task generation, digests, health checks, reflection.
   - Event-driven triggers for Telegram intake, approval decisions, connector events, arena votes.

4. **Agent layer**
   - Registry per agent with: role, scope, system prompt, required context, tools, input validation, output schema, quality checks, escalation rules.
   - Agents coordinate through shared task state and shared memory. Not separate chatbots.

5. **Brand-isolated memory**
   - Each brand has its own Brand Bible and retrieved context.
   - No cross-brand leakage. Retrieval scoped by brand ID at the query layer, not the prompt layer.

6. **Connector registry**
   - Connection status, credential validation, permissions, health checks, rate limits, retries, logs, last successful sync, supported actions.
   - A connector is "connected" only when a real API call succeeds.

7. **Approval and execution governance**
   - Risk tiers T0 (auto read/analyze) → T1 (auto into queue) → T2 (approval or notify) → T3 (mandatory approval, 2FA, two-step confirm) → T4 (forbidden).
   - Kill switch, dry-run mode, budget limits, rollback where technically possible.
   - No external mutation without the required approval.

8. **Real intake**
   - Telegram: receive message or attachment → download → extract (PDF, DOCX, PPTX, XLSX, images via OCR, audio/video via transcription, URLs, text) → ask which brand → retrieve brand context → generate deliverables → persist source, extracted text, selected brand, outputs, and status.
   - Unsupported or unreadable content must be reported exactly. Never pretend it was read.

9. **Daily work desk**
   - Daily task generation from: responsibilities, active campaigns, brand priorities, deadlines, outstanding tasks, performance problems, new content, research opportunities, scheduled reporting, pending approvals.
   - "Today's Work" opens the actual task for that date, not a generic dashboard.
   - Every task shows: name, brand, agent, objective, priority, deadline, status, inputs, dependencies, expected deliverable, execution button.
   - Pressing a task opens: brief, brand context, source material, research and evidence, assigned agent, execution instructions, live progress, deliverables, quality checks, approval controls, execution history.
   - Execute runs the task for real.

10. **SEO/GEO engine**
    - Keyword discovery with no fabricated volume or difficulty.
    - Intent classification, clustering by shared intent.
    - Page architecture: one primary page per intent group.
    - Internal-link graph: hubs, supporting pages, orphans, broken links, anchor opportunities.
    - Show how each page contributes to topical authority and customer journey.

11. **Specialist agents**
    - Marketing Director, Strategist, Market Research Analyst, Brand Strategist, SEO Specialist, GEO Specialist, Content Strategist, Copywriter, Social Media Manager, Community Manager, Creative Director, Graphic Design Assistant, Video Scriptwriter, Performance Marketing Specialist, Google Ads Specialist, Meta Ads Specialist, Email Marketing Specialist, CRM Specialist, CRO Specialist, Web Analyst, Marketing Data Analyst, Marketing Operations Manager.
    - Each wired into the orchestrator. No isolated bots.

12. **Real integrations**
    - Telegram, Google Search Console, GA4, PageSpeed, Google Ads, Meta Ads, WordPress, LinkedIn, Instagram, Facebook, TikTok, YouTube, email providers, CRM platforms, scheduling tools, GitHub, research providers, file storage, AI model providers.
    - Official APIs only. Where a credential is missing, the connector is unavailable and the UI says so.

---

## PART 2 — DESIGN ARENA (FULL PLATFORM)

Build Design Arena as a complete platform inside the OS — not a single voting screen. It must do everything a standalone design-model arena does, and be wired into the engine, brand memory, Content Studio, and Brain.

### 2.1 Dashboard routes (all must work)

- `/arena` — generation + voting arena
- `/arena/new` — new battle (brief, format, models, mode)
- `/arena/leaderboard` — global and per-category rankings
- `/arena/leaderboard/:category` — category detail
- `/arena/battles` — history, filters, replay, share links
- `/arena/battles/:id` — battle detail with reproducible position map
- `/arena/models` — model registry, health, cost, latency
- `/arena/models/:id` — per-model profile: Elo history, strengths, failure modes
- `/arena/routing` — routing rules per format and per brand
- `/arena/tournaments` — multi-round and N-way tournaments
- `/arena/agentic` — agentic web dev arena
- `/arena/analytics` — win rates over time, category strengths, cost-adjusted rankings
- `/arena/settings` — Elo config, categories, voting rules, anti-gaming thresholds

### 2.2 Generation surface

Support these output formats, each with a real renderer and real preview:

1. Social image (square, portrait, story)
2. Carousel (multi-slide, full copy per slide)
3. Ad creative (static + copy variants)
4. Email template (rendered HTML + text fallback)
5. Landing page (multi-file HTML/CSS/JS, live preview in sandboxed iframe)
6. Presentation (multi-slide deck)
7. Logo / brand asset (SVG + PNG)
8. UI component (React + Tailwind, rendered live)
9. Full web app (agentic — see 2.6)
10. Video storyboard / scene direction (script + shot list + stills)

Each format declares: renderer, storage type, preview mode, judging rubric, eligible models.

### 2.3 Battle modes

- **Pairwise blind** (default): 2 models, hidden identity, vote A / B / tie / both bad / skip.
- **N-way blind**: 3–6 models in one round, ranked or scored.
- **Tournament**: bracket over multiple rounds; winners advance; final Elo weighted higher.
- **Sparring**: same model twice with different prompts or temperatures, to isolate prompt effect.
- **Prompt battle**: same model, two competing prompts from the user, to test prompt engineering.
- **Team battle**: two multi-agent pipelines compete (e.g. two different orchestration strategies).
- **Public-link voting**: generate a shareable battle link so someone outside the OS can vote; identity still hidden until vote.

Every battle stores: brief, format, brand, model set, prompts, temperature, seed, position map, outputs, latency, cost, votes, timestamps.

### 2.4 Voting and ranking

- Blind until vote. Reveal overlay shows model names, latency, cost, Elo delta.
- Elo per category with K-factor config (default 32, decay to 16 after 30 battles).
- Bradley-Terry as an alternative ranking mode, selectable per category.
- Minimum battle count (default 10) before appearing on a leaderboard.
- Wilson confidence interval displayed alongside Elo.
- Tie = 0.5, both bad = 0, weights configurable.
- **Cost-adjusted ranking**: Elo normalized per dollar and per second, shown as a second column.
- **Style-controlled ranking**: rank with and without style bias removed.
- Elo history per battle so any leaderboard can be replayed to a past date.
- Elo math unit-tested; no approximations.

### 2.5 Model registry

Real providers through one `ArenaProvider` abstraction. Each adapter declares supported formats, cost per call, typical latency, and health.

- Image: DALL·E 3, Flux, Ideogram, Recraft, Stable Diffusion (API), Gemini image
- Code / HTML / UI: GPT-4o, Claude Sonnet, Gemini Pro
- Video / storyboard: available video and multimodal providers
- Layout: any multimodal model that outputs HTML/CSS/SVG

A model with no key is marked **unavailable** and skipped. Never faked. Health check per model, on demand and on schedule.

### 2.6 Agentic web dev arena

Separate arena type for long-horizon agent building:

- Prompt → agent given a real repo scaffold and tool access (file write, shell, browser, package install) → produces a multi-file working app.
- Judged on: does it build, does it run, does it match the brief, tool-call efficiency, failure recovery, final diff quality.
- Scored by the user and by automated checks (build succeeds, tests pass, no console errors, Lighthouse threshold).
- Elo tracked separately from single-shot design Elo.
- Every run stored with full tool-call trace for replay.

### 2.7 Routing

- Per format × brand: choose top-ranked model, or a fallback chain.
- "Preview which model would be used" button before committing.
- Routed model automatically used by Content Studio and the engine for that format and brand.
- Routing changes written to audit with actor and reason.

### 2.8 Integration with the OS

- Brand Bible injected into every arena prompt automatically.
- Approved outputs pushed to Content Studio as drafts in one click.
- Every battle, vote, Elo change, tournament, and routing change written to audit.
- Arena actions are risk tier T1.
- RBAC: `arena:generate`, `arena:vote`, `arena:admin`, `arena:route`.
- Brand isolation enforced at the query layer.
- Brain can propose battles ("your carousel outputs are weakest — run a tournament?").

### 2.9 Analytics

- Win rate over time per model, per category, per brand.
- Category strength matrix (which model wins where).
- Cost per win, latency per win.
- Prompt sensitivity: how much Elo moves with prompt changes.
- Failure taxonomy: which models fail on which formats, and how.

### 2.10 Anti-gaming

- Randomize A/B per battle, store `position_map` for reproducibility.
- Hide identity and Elo until after vote.
- Reject duplicate votes from the same voter on the same battle within 24h.
- Cap votes per voter per day.
- Detect and log: always-picking-position-A, vote timing anomalies, coordinated voting.
- Minimum battle count before leaderboard entry.

---

## PART 3 — THE BRAIN (COGNITIVE CORE)

Build the OS a persistent brain: a cognitive core with memory, a self-model, a reflection loop, and a real communication channel to the owner. This is the part that talks to you.

### 3.1 Memory

- **Episodic**: every event, task, battle, decision, message, outcome — timestamped, attributable.
- **Semantic**: facts about brands, audiences, competitors, performance, playbooks.
- **Procedural**: what worked, what failed, in what context, with what result.
- Scoped by brand where relevant; global where legitimately shared.
- Retrieval with recency, relevance, and importance weighting.
- Memory is written by the engine, not just by chat. Every task outcome updates it.
- Owner can inspect, correct, and delete any memory entry from the UI.

### 3.2 Self-model

A live internal state the Brain can report on:

- Current goals and their progress.
- What it is working on right now.
- Open loops (waiting on approvals, blocked tasks, unanswered questions).
- Confidence per active area.
- Recent failures and what it changed as a result.
- Budget and rate-limit headroom.
- Connector health.
- What it does not know and needs from the owner.

### 3.3 Communication with the owner

**Channels (all real):**
- Web chat inside the OS (`/brain`), threaded, with citations to memory and tasks.
- Telegram DM — text and voice notes, with transcription.
- Proactive messages initiated by the Brain, not only replies.
- Daily briefing and weekly retrospective, scheduled.
- Escalation: when blocked, it asks, it does not silently stall.

**What it must be able to answer, with evidence:**
- "What are you working on?" → current tasks, states, next step.
- "Why did you do X?" → decision trace, evidence, sources.
- "What should I do next?" → ranked recommendations with reasoning and risk tier.
- "What's blocking you?" → exact blockers and what it needs.
- "How are the brands doing?" → per-brand status from real data.
- "What did you learn this week?" → reflection output.

**Tone and voice:** configurable per brand and globally. Default: direct, specific, no filler. It cites sources. It says "I don't know" when it doesn't.

### 3.4 Reflection loop

Scheduled (default nightly and weekly):

- Review the day's tasks, failures, approvals, rejections, and votes.
- Identify patterns: recurring failures, consistently rejected drafts, weak categories in the arena, connectors degrading.
- Update procedural memory and playbooks.
- Propose concrete changes: new routing rules, new prompts, new task priorities.
- Write the retrospective to memory and to the audit log.
- Deliver the summary to the owner on their preferred channel.

Reflection proposes; it does not self-modify code or permissions. Changes to routing, prompts, and priorities require approval per risk tier.

### 3.5 Brain ⇄ Engine

- Brain reads the full engine state (tasks, queue, connectors, arena, approvals).
- Brain can create tasks, propose battles, request research, draft messages — all through the orchestrator, all risk-tiered.
- Brain never bypasses approval gates.
- Every Brain action is audited with the same rigor as any agent.

### 3.6 Boundaries

- No unbounded autonomy. T3 and T4 rules apply to the Brain exactly as to any agent.
- No self-modification of its own guardrails.
- No memory writes that contradict explicit owner corrections.
- Every proactive message has a mute and a frequency control.

---

## PART 4 — CONNECTIONS & IDENTITY MANAGER

Add a **Connections** module that manages the user's own accounts: add, switch, log in, log out, revoke, remove. Multiple accounts per service. Per-brand assignment.

**Routes:** `/connections`, `/connections/add`, `/connections/:id`, `/connections/browser`.

**Account types:**
- **Google** — OAuth 2.0, multiple accounts. Gmail, Calendar, Drive, Sheets with per-scope grants. Active account switchable per brand.
- **Microsoft 365** — same pattern via Microsoft Identity.
- **Email (IMAP/SMTP)** — any provider the user owns. Multiple accounts, per-brand assignment.
- **AI providers** — OpenAI, Anthropic, Google Gemini, DeepSeek, Groq, OpenRouter. User-entered API key, encrypted at rest, never displayed again. Multiple keys per provider allowed.
- **Other SaaS** — any service with OAuth or API key.

**Lifecycle (all must work):**
- **Add** — OAuth redirect or API key form. Callback validated. Tokens encrypted.
- **Switch** — active account per service, globally or per brand.
- **Re-authenticate** — expiry or revocation triggers a re-connect prompt.
- **Health check** — on demand and scheduled. States: connected / degraded / expired / revoked.
- **Revoke** — call provider's revoke endpoint, delete tokens, audit.
- **Remove** — soft-delete with 30-day recovery, then hard-delete. Cascade cleanly or block with dependent list.
- **Usage & cost** — per account, per provider, per brand. Monthly rollup. Budget caps enforced.

**In-OS browser pane (manual login only):**
- Sandboxed pane at `/connections/browser`.
- User types their own credentials into the service's own login page.
- Session cookies encrypted, isolated per account, per service.
- No credential capture, no replay, no automation where ToS prohibits it. Where an API exists, the API is used and the pane says so.
- For settings, billing, dashboards, reading. User drives.
- Every open, navigation, close written to audit.

**Wiring:**
- Task engine selects the correct account per brand automatically.
- Agent layer and Brain read and write through Connections, never through raw credentials.
- Design Arena and Content Studio inherit the active AI provider per brand.
- Every outbound call carries the account ID in logs and audit.
- RBAC: `connections:read`, `connections:manage`, `connections:revoke`. Owners and admins only for revoke and remove.
- Secrets never leave the vault.

---

## PART 5 — DEFINITION OF DONE

Demonstrate in a clean/staging environment with raw output attached.

**Engine**
1. App starts.
2. Migrations run from scratch on an empty database.
3. Daily task generation is idempotent.
4. Today's Work opens the correct date's work.
5. A task can be opened, executed, and persisted.
6. Failed execution is not marked completed.
7. Telegram receives a document → downloads → extracts → asks for brand → retrieves brand context → generates brand-specific content.
8. Full carousel copy and video scripts produced.
9. Long content delivered as a document.
10. Task library loads.
11. SEO keyword clustering works.
12. Page architecture and internal-link graph can be generated.
13. Connector health checks accurately report status.
14. Approval controls prevent unauthorized external actions.
15. Audit history records every execution attempt.

**Design Arena**
16. Generate a landing page with two real models; both render live; vote cast; Elo recalculates; leaderboard updates.
17. N-way battle with 4 models completes and ranks.
18. Tournament runs 3 rounds and produces a winner with weighted Elo.
19. Battle detail replays reproducibly from `position_map`.
20. Category leaderboard filters by format and brand.
21. Cost-adjusted and style-controlled rankings both display and differ from raw Elo.
22. Agentic arena run produces a multi-file app, build check passes, tool-call trace stored.
23. Routing rule set → Content Studio for that format + brand uses routed model.
24. Elo math unit tests pass.
25. Brand isolation: arena battles in brand A never leak into brand B.
26. RBAC blocks unauthorized voting, generation, and routing edits.
27. Shareable battle link works and hides identity until vote.
28. Anti-gaming: duplicate vote rejected, position bias logged.

**Brain**
29. `/brain` chat answers "what are you working on" with real task state and citations.
30. Telegram voice note → transcribed → answered.
31. Daily briefing delivered on schedule to the configured channel.
32. Weekly retrospective written to memory and delivered.
33. Brain reports exact blockers when asked.
34. Brain corrects itself after an owner memory correction.
35. Every Brain action appears in audit with actor and risk tier.
36. Mute and frequency controls work.

**Connections**
37. Connect two Google accounts; switch; revoke one; remove one.
38. Connect an IMAP account; send a real email; receive a real reply.
39. Add two AI provider keys; see cost per account; hit a budget cap; see the block.
40. Re-authenticate an expired token from the UI.
41. Browser pane: log in manually, close, reopen, session persists.
42. RBAC blocks non-admin revocation.
43. Brand isolation: removing an account used by a brand blocks with dependent list or cascades per settings.

---

## PART 6 — EVIDENCE REQUIRED

For each phase:
- Files created.
- Files modified.
- Features implemented.
- Exact commands run.
- Raw test output.
- Acceptance criteria passed (numbered against Part 5).
- Remaining dependencies.
- Exact next step.

No claim of completion without raw output attached.

---

## PART 7 — BLOCKER PROTOCOL

If any of the following cannot be met, **stop and report** — do not substitute a stub, mock, or fake:

- A provider key is missing.
- A provider does not support OAuth or API keys.
- A token cannot be refreshed.
- A format has no supported model.
- A migration cannot run.
- An integration has no credentials.
- A Design Arena feature in Part 2 has no equivalent in the live product you can verify.

State exactly what is missing, what setup is required, and which Definition-of-Done items are blocked. Then continue with everything else that is not blocked.

---

## START

1. Inspect the existing repository.
2. Reconcile Part 2 against the live Design Arena product; report gaps.
3. Produce a gap analysis against Parts 1–4.
4. Implement Phase 1 of the Rollin Engine (orchestrator, queue, state machine, audit).
5. Then Design Arena (generation → battles → Elo → routing → agentic → analytics).
6. Then Brain (memory → self-model → chat → reflection → proactive).
7. Then Connections.
8. Run the full Definition of Done.
9. Report with evidence.

Do not stop at planning.

---

# ARCHITECTURAL IMPROVEMENTS, RECONCILIATION & IMPLEMENTATION GUIDANCE

The sections below capture the reconciliation findings, system architecture improvements, and operational guardrails to apply alongside Parts 0–7 during implementation.

## A. Phase 0 Live Design Arena (`designarena.ai` / Intelligence) Reconciliation & Improvements
1. **Separate Agentic vs. HTML/Single-Shot Leaderboards:** Live Design Arena separates **DesignArena (Agentic)** and **DesignArena (HTML)** alongside image, video, slides, and UI categories, using blind pairwise/multi-model comparisons and statistical ratings. Part 2 matches this split and adds brand-scoped routing, cost-per-win/latency-per-win analytics, sparring/prompt/team battles, public blind-vote links, and one-click push into Content Studio.
2. **Bradley-Terry & Tournament Formats:** Design Arena uses multi-model draws and head-to-head/tournament evaluation powered by Bradley-Terry / rating calculations with confidence intervals. Part 2 includes Bradley-Terry alongside configurable Elo (with K-factor decay), Wilson confidence intervals, and explicit sparring, prompt battles, team battles, and public blind-voting links.
3. **Deterministic Style-Controlled Ranking:** Because public arena leaderboards highlight score vs. cost/latency trade-offs while Part 2 specifies **style-controlled ranking**, define style control deterministically in code (for example, normalizing length, boilerplate/framework tokens, or layout density covariates in rating/regression calculation) so it is unit-testable and non-arbitrary.
4. **Editable Source Artifacts on Content Studio Handoff:** Ensure one-click push to Content Studio preserves not only rendered previews/outputs, but also the prompt, model metadata, and editable source artifacts (such as HTML/CSS/JS, React/Tailwind code, slide structures, or storyboard JSON).

## B. Rollin Engine Architecture & Governance Improvements
1. **Append-Only State Machine & Audit Log:** Enforce strict transitions across `Queued`, `Ready`, `Running`, `Draft Ready`, `Awaiting Approval`, `Executing`, `Verifying`, `Completed`, plus `Blocked`, `Failed`, `Rejected`, `Cancelled`, and `Retry`. Record every transition in an append-only audit log containing `id`, `task_id`, `brand_id`, `actor_type`, `actor_id`, `from_state`, `to_state`, `reason`, `risk_tier`, `metadata_json`, and `created_at`.
2. **Idempotency Keys & Retries:** Key daily task generation runs and external mutations by `(brand_id, idempotency_key)` so worker retries, timeouts, and cron re-runs never duplicate tasks or external side effects.
3. **Query-Layer Brand Isolation:** Require `brand_id` on all memory, task, routing, and document queries at the repository/SQL layer (`WHERE brand_id = $1`), never relying solely on system prompt instructions.
4. **Risk Governance (`T0`–`T4`):** Gate execution behind a policy evaluator checking `risk_tier`, global and per-brand `kill_switch` flags, `dry_run` mode, spend caps, and required approval / 2FA / two-step confirmation before any external mutation.

## C. Design Arena, Brain & Connections Implementation Improvements
1. **Unified `ArenaProvider` & Format Registry:** Standardize adapters (`generate`, `healthCheck`, `estimateCost`) across image, code/HTML/UI, layout, and video/storyboard providers. Mark any provider missing credentials or failing health checks as `unavailable` and exclude it from selection.
2. **Reproducible Battles & Anti-Gaming Controls:** Persist `position_map` (randomized slot-to-model assignment), `seed`, `temperature`, `prompt_hash`, `latency_ms`, and `cost_usd`. Enforce per-voter/24h deduplication, daily vote caps, and anomaly logging for position-A streaks, rapid-fire voting, and coordinated clusters.
3. **Tri-Layer Memory & Controlled Reflection:** Store `episodic`, `semantic`, and `procedural` memories with `brand_id` (or `NULL` for explicit global entries), recency/importance/relevance weighting, and owner inspection/edit/delete controls. Run scheduled reflection jobs that propose routing, prompt, or task updates through T2/T3 approval gates without modifying guardrails or overriding explicit owner corrections.
4. **Connections Vault & Sandboxed Browser Pane:** Encrypt OAuth tokens, API keys, and isolated `/connections/browser` session profiles at rest; attach `connection_id` to every outbound call and audit event; enforce RBAC (`connections:read`, `connections:manage`, `connections:revoke`) and 30-day soft-delete / dependent-brand checks.