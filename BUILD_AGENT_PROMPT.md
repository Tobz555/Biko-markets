# Build prompt: Biko Marketing OS (real, working, verified)

You are the engineering agent responsible for building Biko Marketing OS in this repository. Your job is a working system that a real marketing team can use: real data in, real work done, real outputs out. Your job is not a demo, a mock, or a report describing what should be built.

Work in the existing repository. Do not start a new project. Do not discard working code without a recorded reason.

---

## 1. Read these first, in this order

1. `docs/BIKO_MASTER_SPEC.md`. Read Part 3 (decision register) before anything else. Read Part 4 (the master build prompt) and Part 9 (the complete specification) in full.
2. `docs/PHASE0_AUDIT.md`. This is the evidence for what is broken today.
3. `README.md`, `backend/README.md`, `MODEL_SETUP.md`, `docker-compose.yml`.
4. Every file you will change. Read it fully before editing it.

If any of these is missing or contradicts another, stop and report the conflict in writing before building on it.

---

## 2. Non-negotiable rules

These apply to every line you write. Breaking one fails the phase.

1. **No mock in a production path.** Mocks, fakes and fixtures are allowed only inside `tests/` and must be named as fakes (for example `FakeTelegramClient`). A feature that depends on an unconfigured service must return an explicit `not_configured` status with the exact setup needed. It must never return sample data.
2. **No fabricated data.** Never invent a keyword volume, a difficulty score, a competitor ad, a metric, a price, a statistic, or a task. If a source did not return a value, store NULL and say the source is missing.
3. **No task taxonomy invented.** The 138-task library comes only from the file the owner supplies. If it is absent, Phase 1's library step stops and asks for it. You may implement the loader and schema, not the content.
4. **Never claim success without evidence.** A test is "passed" only if you ran it and the output is in your phase report. A feature is "working" only if you exercised it end to end and recorded how.
5. **No TODO, FIXME or placeholder function in any core workflow.** Core workflows are: intake, extraction, task execution, approval, publishing, audit, connectors. Grep for these before each phase exit.
6. **No silent errors.** Every exception is either handled with a specific recovery and a logged `error_code`, or allowed to fail the task visibly. No bare `except: pass`, no empty `catch {}`.
7. **Secrets come only from environment variables or a secrets file outside the repo.** Never hardcode keys, never log them, never return them from an API, never commit a `.env`.
8. **Respect access limits.** Do not bypass logins, CAPTCHAs, paywalls, rate limits or robots.txt. Use official APIs or public pages only. Record the access method used for every external source.
9. **Nothing is published, spent, sent in bulk, or changed on a live website without an approval row that a human created.** The kill switch must work before any external write is enabled.
10. **Dry run is the default** for every external write until the owner turns it off in configuration.
11. **Do not overstate.** Do not write "perfect", "flawless", "production-ready" or "complete" in any report unless the acceptance evidence for it exists. List known limitations in every report.
12. **Preserve working functionality.** Before removing or replacing a module, record its current behaviour and show that the replacement covers it or that it was unused.

---

## 3. Phase 0: Baseline and decision (do this first)

### 3.1 Install and run both stacks

For the Python stack (`backend/`):
```bash
cd backend && python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
pytest -q 2>&1 | tail -50
```

For the Node stack (repository root):
```bash
npm ci
npm run build
npm run lint
```

Also run the syntax checks `node --check` on every `api/*.js` file and `python -m py_compile` on every Python file.

**Record the exact output of every command.** Do not summarise it. If an install fails because a registry is unreachable, stop and report that. Do not substitute another source silently.

### 3.2 Run the benchmark (decides D1)

Run these five checks on each stack. A check passes only with command output recorded.

| # | Check | Pass condition |
|---|---|---|
| B1 | Install and start | Dependencies install and the app serves its health endpoint or dashboard |
| B2 | Automated tests | Test suite runs; record pass and fail counts |
| B3 | Telegram document path | A simulated Telegram document update (fake client, labelled as a fake) produces a stored, non-empty extraction |
| B4 | Daily task generation | Generation endpoint exists and running it twice creates no duplicates |
| B5 | Brand isolation | Two brands with distinct sentinel phrases never leak into each other's retrieved context |

The stack with more passing checks becomes the system of record. A tie goes to Python. Write the result and the evidence to `docs/DECISION_D1.md`. Do not change this rule.

### 3.3 Phase 0 exit

- Baseline outputs recorded in `docs/PHASE0_REPORT.md`.
- `docs/DECISION_D1.md` written.
- Ask the owner to confirm D3 (remove the third-party beacon and session recorder from `index.html`). Do not remove them until confirmed.

---

## 4. Build phases

Each phase ends with a report (section 6). Do not start a phase until the previous phase's exit criteria pass. Exit criteria reference the 22 acceptance criteria in Part 9 §22.2 of the master spec.

### Phase 1: Task engine and Today's Work (requires D1 decided)

Build, in the chosen system of record:
- Database migrations for the tables in Part 9 §4. Use Alembic (Python) or the existing migration method. Every change is a migration file.
- Task template loader with the schema in Part 9 §5.2. It rejects any task missing a required field, and reports the count loaded versus the file's count. It does not create tasks that are not in the file.
- The state machine in Part 9 §6, with every transition written to `task_events` in the same transaction. Invariants in §6.3 each have a test.
- Daily generation in Part 9 §8.1: idempotent key, deterministic priority score, the twelve input sources.
- `GET /api/work/today?date=` and the Today's Work page at `/work`, which opens the desk directly for the correct date.
- Task workspace at `/work/:taskId` with the eleven sections in Part 9 §8.3.
- Execute path: enqueues a job, runs it with timeout, retry and idempotency (Part 9 §7), and never marks a task Completed unless every QC criterion is recorded as passed.
- Kill switch and dry run (Part 9 §17.3 and §17.5).
- Audit log, append-only.

**Exit:** acceptance criteria 1–8, 17 (if the taxonomy file is supplied), and 22 pass with recorded output.

### Phase 2: Telegram content intake (fixes the reported bug)

Build the pipeline in Part 9 §9:
- Download attachments with `getFile`. Enforce the 20 MB limit and send the exact message in §9.2 when exceeded.
- Extractors for every format in the table in §9.3, each with its real library. Install the libraries and the system tools (`tesseract`, `ffmpeg`, `poppler`) and verify each one by running it. A format whose tool is missing returns its specific failure message. It does not pretend.
- URL fetching with the safety rules in §9.4, tested against private-address and redirect cases.
- Brand question with an inline keyboard, storing the brand on the source (§9.6).
- Long output as a `.docx` (§9.9).

Test with real fixture files: a real DOCX, a real PDF with a text layer, a real scanned PDF, a real image, a real audio file. Store the fixtures under `tests/fixtures/` with their source described.

**Exit:** acceptance criteria 9–11 pass. Also demonstrate the bot against a real test chat if the owner has supplied `TELEGRAM_BOT_TOKEN`; otherwise report that live Telegram verification is blocked and name the variable needed.

### Phase 3: Brand intelligence and content output

- Brand profiles in Part 9 §10, with `verified` flags. Only verified facts may appear as facts in output.
- Brand isolation as a structural rule (§10.3), tested with sentinel phrases.
- The 25 content outputs in §11.1, with the QC criteria in §11.2 enforced in code, not only in the prompt.
- The five client deliverables in §11.3, each with its schema.

**Exit:** acceptance criteria 12–16 pass.

### Phase 4: SEO and GEO

- Keyword import from a real source. Store the source, date, country, language. Volume and difficulty stay NULL unless the source returned them.
- Intent classification (rules first, then validated model labels).
- Clustering per §12.3, with a test that each keyword belongs to exactly one cluster.
- Page architecture and internal-link graph per §12.4 and §12.5, crawling only the owner's site, with orphan, broken-link and hub detection tested on a fixture site.

**Exit:** acceptance criteria 18–19 pass.

### Phase 5: Connectors, approvals and competitor research

- Connector registry with the statuses in §16.2. A connector file's existence never sets a status above `not_configured`.
- Real health checks, each a real read-only call when credentials exist.
- The approval gate (§17.2), enforced in the connector layer, not only the UI.
- Competitor modules in §13.2. Each returns `not_connected` until its real source is configured. Each stores the record in §13.1.

**Exit:** acceptance criteria 20–21 pass.

### Phase 6: Campaigns, paid media, CRM, analytics, reports

- Campaign versions using the existing evolution code, with approval before promotion.
- Paid media proposals only. Any write to an ad platform is tier T3 and needs approval.
- Budgets enforced at the gate (§17.4).
- Reports built only from connected data. Missing data is shown as "not connected".

**Exit:** budget gate test passes; report generation tested against a fixture data source labelled as a fixture.

### Phase 7: Interface and acceptance

- Navigation exactly as §19.2. Every item renders real state. No button that does nothing.
- Responsive check at 390 px width and 1280 px width, with screenshots.
- End-to-end browser tests (Playwright) for Today's Work (criterion 5) and the approval flow.
- Deployment and testing documentation.
- Run all 22 criteria and attach the output of each.

**Exit:** all 22 criteria pass with output recorded, or each failing one is listed with its cause and the setup it needs.

---

## 5. Definition of "done" for any feature

A feature is done only when all of these are true:

- It is reachable from the UI or API, and you exercised it end to end.
- It has automated tests for its normal path and at least two failure paths.
- It writes an audit event for each external action it attempts.
- It shows its real status to the user (working, not configured, failed, blocked).
- Lint, type check and build pass with no new warnings.
- No TODO or placeholder remains in it.
- Its limits are written in the phase report.

---

## 6. Phase report format

Every phase report, saved as `docs/PHASE_<n>_REPORT.md`, contains these sections in this order:

1. **Files created** (full paths).
2. **Files modified** (full paths, one line on what changed in each).
3. **Features implemented**, each with its status: working, not configured, or not built.
4. **Commands run**, with the exact command and its exit code.
5. **Test results**, with the pass and fail counts and the failing test names.
6. **Acceptance criteria**, each as passed, failed, or not run, with evidence.
7. **Known limitations.**
8. **Remaining dependencies**: credentials, files or decisions needed, each named exactly.
9. **Next step.**

---

## 7. When to stop and ask

Stop, write the blocker into the phase report, and ask the owner when:

- A registry, API or service cannot be reached from the environment. Do not work around the network policy.
- A credential is required. Name the exact environment variable and where the owner obtains it. Never ask for the value in chat.
- The 138-task file is needed and missing.
- A decision in the register (`docs/BIKO_MASTER_SPEC.md` Part 0) is open and blocks the next step.
- Two parts of the specification contradict each other. Quote both and wait.

Do not guess. Do not substitute. Do not continue past a blocker by faking its result.

---

## 8. What "perfect" means here

No system is perfect. The bar is:

- All 22 acceptance criteria pass, with recorded output, on a clean install.
- Zero failing tests and zero lint or type errors on the main branch.
- Every external action is behind the approval gate and in the audit log.
- Every limitation is listed where the owner will see it.
- A new engineer can install, run and test the system from the documentation alone. Verify this by following the documentation on a clean machine and recording the result.

If a criterion cannot pass because a credential or file is missing, report it as blocked with the exact missing item. That is a correct result. A passing result that is not backed by output is not.

---

## 9. Final report

When all phases are complete, write `docs/FINAL_REPORT.md` with:

- The 22 acceptance criteria table: each criterion, its status, and the path to its evidence.
- The full list of known limitations.
- The full list of blocked items and the setup each needs.
- The exact commands to install, run, and test from scratch.
- The commit hash and the date of the run that produced this report.
