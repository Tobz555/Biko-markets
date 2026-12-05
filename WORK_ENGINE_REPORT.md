# Work engine report: task IDs, task library, lifecycle, job queue, scheduler, commands

Scope: the stdlib-only work engine in `backend/app/work/`, with tests in `backend/tests/work/`.
Spec references are to `docs/BIKO_COMPLETE_SPEC.md` and `docs/COMMANDS_SPEC.md`.

This is the engine layer only. It is not the whole Biko OS. See "Not built".

## Commands run

| Command | Exit | Result |
|---|---|---|
| `python3 -m py_compile app/work/*.py tests/work/*.py` | 0 | compiles |
| `PYTHONPATH=. python3 -m unittest discover -s tests/work -p 'test_*.py' -v` | 0 | `Ran 127 tests` / `OK`, no warnings |
| same, repeated 3 times | 0, 0, 0 | `OK` each time |

Environment: Python 3.13.18, SQLite 3.53.1. Package installs are blocked, so the engine uses the
standard library only.

## Tests per module

| Module | Tests |
|---|---|
| ids | 12 |
| taxonomy | 22 |
| state | 26 |
| jobs | 18 |
| scheduler | 19 |
| commands | 30 |
| **Total** | **127, all passing** |

## Mutation checks

Each check copies the package, breaks one rule, and runs the suite. A rule is covered only if its
mutant fails.

| Mutant | Result |
|---|---|
| Drop the QC check before `Completed` | caught |
| Allow `Failed -> Completed` | caught |
| Skip the existing-slot check in the scheduler | caught (test added after the first run missed it) |
| Deferred instead of immediate write lock | caught by the 8-thread claim test (added after the first run missed it) |
| Let the system unblock a task (owner-only rule removed) | caught |
| Claim without status guard | not evaluated: the sed pattern spans lines. Under `BEGIN IMMEDIATE` the guard is defence in depth. |

## Features and status

| Feature | Spec | Status |
|---|---|---|
| Task ID format `<CODE>-<NNN>`, 12 discipline codes | §5 | working, tested |
| Permanent IDs; numbers never reused; registry in SQLite | §5.3 | working, tested |
| Explicit IDs checked against discipline; conflicts refused | §5.3 | working, tested |
| Renamed task keeps its ID | §5.3 | working, tested |
| Task library loader: §5.2 fields, QC required, tier and approval rules | §5.2, §5.3 | working, tested |
| Duplicate merge (same name and algorithm); file count vs loaded | §5.3 | working, tested |
| Missing library file: refused, nothing written | §5.3 | working, tested |
| Automatic ID assignment for tasks without an ID (opt-in) | §5 | working, tested |
| Transition table, invariants 1–5 | §6.2, §6.3 | working, tested |
| Dependency check on `Queued -> Ready`, same brand only | §7.1 step 3 | working, tested |
| Owner decision on a Blocked task: unblock, or delete (cancel) | §6.2 (gap closed by owner) | working, tested |
| Approval recorded in the same transaction as its transition; humans only | §6.2, §17 | working, tested |
| Kill switch blocks execution and job claims | §17.3 | working, tested |
| Job queue: idempotent enqueue, atomic lease, retries 2/8/30 s, max 3 attempts | §7.2, §7.4 | working, tested |
| Auth and permanent errors never retry | §7.2 | working, tested |
| Handler timeout (transient) | §7.2 | working, tested; see limitation 2 |
| Expired-lease reclaim counts as an attempt | §7.4 | working, tested |
| Cron-subset scheduler (5 fields, UTC) | §7.4 | working, tested |
| Idempotent schedule slots; missed runs coalesced | §7.4 | working, tested |
| Append-only audit log (database triggers) | §17 | working, tested |
| 20 marketing commands: parse, validate, help, bind, invoke | COMMANDS_SPEC Part 12 | working, tested |
| Provisional task IDs for the 4 commands with no library task | COMMANDS_SPEC §12.6 | working, tested; IDs need owner confirmation |
| Commands run only when bound to a loaded, active template | COMMANDS_SPEC §12.6 | working, tested |
| Idempotent command invocation keyed on the update ID | COMMANDS_SPEC §12.1 | working, tested |

## Task IDs assigned

| Command | Task ID | Status |
|---|---|---|
| `/content-ideas` | CNT-001 | provisional, needs owner confirmation |
| `/brand-story` | BRD-001 | provisional, needs owner confirmation |
| `/growth-tips` | STR-001 | provisional, needs owner confirmation; discipline 1 is my choice |
| `/strategy-check` | STR-002 | provisional, needs owner confirmation; discipline 1 is my choice |
| the other 16 commands | none | pending the owner's 138-task file |

A provisional command cannot run until the owner binds it with `commands.bind` (owner-only) and a
template with that ID is loaded. Until then `invoke` returns `not_bound` and creates nothing.

## Blocked tasks: the owner's decision

Spec §6.2 gave no exit from `Blocked`. The owner decided: the owner can unblock a task, or delete it.

- **Unblock**: `decide_blocked(..., "unblock")` returns the task to `Queued`. It still needs its
  dependencies Completed before it can become `Ready`. Unblocking cannot skip a dependency.
- **Delete**: `decide_blocked(..., "delete")` cancels the task and requires a reason. Rows are never
  removed, because the task's events and the audit log must keep their history. Deletion means
  "cancelled, kept for the record".
- The system cannot make either decision. Only an actor starting with `user:` can.

## Known limitations

1. **Timeouts cannot kill a thread.** On timeout the job is marked failed, but the handler thread keeps
   running until it returns. Its external writes must carry their own idempotency keys.
2. **Time is passed in.** Every function takes `now`. The production worker must pass real UTC time
   for both lease and schedule.
3. **Single-machine SQLite.** Concurrency is tested across threads and connections on one file, not
   across machines or network filesystems.
4. **Cron is UTC only.** A brand in another timezone gets its daily tasks at the UTC time.
5. **Running jobs cannot be cancelled.** Only queued jobs can be cancelled.
6. **Auth failures do not yet mark a connector failed** (§7.2). That needs the connector layer.
7. **Not reconciled with the existing backend.** The existing project uses SQLAlchemy and APScheduler.
   This package has its own SQLite schema. It needs reconciling once decision D1 (the system of record)
   is made. The D1 benchmark has not been run.
8. **No migrations yet.** The schema uses `CREATE TABLE IF NOT EXISTS`. Phase 1 requires Alembic.
9. **Command parameters that need the brand profile are not validated.** Channels, pillars, tone, CTAs,
   verified offers, and country defaults are typed but listed as `unchecked`. The brand registry is not
   built.
10. **Positional command values are not supported.** Spec §12.1 mentions them. The parser rejects them
    with a message. Quoting follows the spec: `key="value with spaces"`.
11. **Brand slugs are not resolved.** Commands take the numeric brand ID. Slugs return `brand_unresolved`
    until the brand registry exists.
12. **Delivery is not built.** Commands create tasks. They do not produce deliverables, send messages,
    or show Today's Work. Those need the execution layer, templates, and the Telegram surface.

## Not built

- The 16 library bindings. They need the owner's 138-task file, which is not in this workspace.
- The 138-task library itself. The loader is ready. The content is not invented.
- Today's Work daily generation and priority score (§8.1).
- HTTP routes (`/api/work/...`), the Today's Work page, the task workspace (§8.3).
- Telegram intake, extraction, brand memory, SEO/GEO, competitor modules, connector registry, UI.
- Phase 0 benchmark (D1) and D3 confirmation (removing the third-party beacon from `index.html`).

## Remaining dependencies

- The owner's 138-task file (exact path to confirm).
- Owner confirmation of the four provisional IDs and their discipline choices (`/growth-tips`,
  `/strategy-check` as discipline 1).
- Network access to npm and PyPI for the baseline checks in `BUILD_AGENT_PROMPT.md` §3.1.
