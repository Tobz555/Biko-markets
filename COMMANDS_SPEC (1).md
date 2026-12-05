## Part 12. Marketing commands: parameterised work and task commands

Status: specification only. Nothing in this part is built or tested.

Each command is both:
- a **Telegram command** (typed in the bot, or from the web command bar), and
- a **task command** that creates a task instance, with parameters, in the task engine (Part 9 §6–§8).

A command is not a fixed template. Each invocation is validated, bound to a real task, executed through the same state machine, audited, and saved as a deliverable. Two invocations with different parameters produce different work.

---

### 12.1 How a command runs

1. **Parse.** `/command key=value key2="value with spaces" positional…` is parsed into a typed object. Unknown keys are rejected with the list of valid keys.
2. **Validate.** The parameters are checked against the command's schema (types, ranges, allowed values). Invalid values are rejected with the exact rule that failed.
3. **Ask for missing values.** If a required parameter is missing, the bot asks for it, one question at a time. If the parameter has allowed values, the question comes with buttons. Pending questions are stored per chat (`awaiting_param(command_id, name)`). `/cancel` clears them.
4. **Resolve brand.** Every command needs a brand. If none is given, the bot shows the registered brands as buttons. Only that brand's profile is loaded (Part 9 §10.3).
5. **Create task instance.** A row in `tasks` with `command`, `params_json`, `brand_id`, `requested_by`, and a unique `idempotency_key` derived from the Telegram `update_id` (or the web request ID). A retried update returns the existing task and creates nothing new.
6. **Execute.** The task runs through the state machine (Part 9 §6) and orchestration (§7). Commands in this part are T0 or T1, so they never wait for approval. They end in Draft Ready and then Verifying, and only reach Completed when their QC checks pass.
7. **Deliver.** Output under about 3,500 characters is sent as a message. Longer output is a `.docx` file. The deliverable is always saved and linked to the task. It also appears on Today's Work.
8. **Audit.** Every step writes an `audit_events` row with `surface` set to `telegram_bot` or `web`.

### 12.2 Rules that apply to every command

- **Brand isolation.** A command reads only the selected brand's profile and sources.
- **Verified facts only.** Facts in output come only from verified brand facts or from the parameters the user supplied. Anything else is marked as an assumption, and the output lists the assumptions.
- **No invented data.** Metrics, volumes, rankings, prices and competitor data come only from connected sources. If the source is not connected, the output says "not connected: <exact setup needed>" and does not estimate.
- **No promised results.** No output may promise rankings, reach, sales or AI citations.
- **Brand-approved elements first.** CTAs, hashtags and claims come from the brand's approved lists. Anything else is flagged for review.
- **Platform limits are checked in code.** Character counts, slide counts, scene counts and runtime estimates are checked by the QC step, not by the prompt alone.
- **Nothing is sent or published.** These commands produce drafts. Publishing, sending email, and creating ads are separate commands, not listed here, and are tier T2 or T3 with approval.

### 12.3 Common parameters (available on every command)

| Parameter | Type | Required | Default | Notes |
|---|---|---|---|---|
| `brand` | brand slug or ID | yes | none (chooser shown) | Only this brand's data is used |
| `lang` | `en` | no | `en` | Output language; more added only when the brand profile has approved copy in that language |
| `note` | free text, max 500 chars | no | empty | Extra instructions. Stored and shown in the task brief. |

---

### 12.4 The twenty commands

For each command: parameters, default values, the task it runs, its risk tier, what data it needs, and what it returns.

#### 1. `/marketing-plan`
Creates a complete digital marketing plan for a brand.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `objective` | `awareness` \| `leads` \| `sales` \| `retention` | yes | none | Chooser shown |
| `period` | `30d` \| `90d` \| `12m` | no | `90d` | |
| `budget` | amount + currency | no | not provided | If absent, the budget section says "not provided" and gives no figures |
| `channels` | list from brand's active channels | no | brand's active channels | Unknown channel rejected |

- **Task:** Campaign brief and strategy (Discipline 1).
- **Risk:** T1.
- **Needs:** Brand profile. Analytics is optional; if connected, baseline figures are included and labelled with their source and date.
- **Returns:** `.docx` plan with objective, audience, positioning, channels, phases, KPIs (targets labelled as proposals), risks, and assumptions.

#### 2. `/content-ideas`
Generates content ideas.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `count` | integer 1–50 | no | 10 | |
| `pillar` | one of the brand's pillars | no | all pillars | Unknown pillar rejected |
| `platform` | channel from brand's active channels | no | all active | |

- **Task:** Content ideation (Discipline 5). New task ID, pending owner confirmation.
- **Risk:** T1.
- **Needs:** Brand pillars and audience.
- **Returns:** Numbered list. Each idea has a pillar, format, one-line angle, and the objective it serves.

#### 3. `/social-post`
Writes a social media post for one platform.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `platform` | `instagram` \| `facebook` \| `linkedin` \| `x` \| `tiktok` \| `threads` | yes | none | Chooser shown |
| `topic` | text, 3–300 chars | yes | none | |
| `tone` | brand tone name | no | brand default | |
| `cta` | approved CTA from brand list | no | brand's default CTA | Free-text CTA is flagged for review |
| `length` | `short` \| `medium` \| `long` | no | `medium` | Sets target length; platform hard limit always applies |

- **Task:** Platform caption (§11.1).
- **Risk:** T1 (draft only).
- **Returns:** Copy-ready post, with character count and the platform limit it was checked against.

#### 4. `/caption-gen`
Generates several captions for one topic or source.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `platform` | as in `/social-post` | yes | none | |
| `topic` | text, or `source=<id>` to use an extracted source | yes | none | Source must belong to the selected brand |
| `count` | integer 1–20 | no | 5 | |
| `hashtags` | `yes` \| `no` | no | `yes` | Hashtags come from the brand's approved list first |

- **Task:** Caption variants (§11.1).
- **Risk:** T1.
- **Returns:** Numbered captions with character counts.

#### 5. `/blog-outline`
Creates a blog outline.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `topic` | text | yes | none | |
| `keyword` | text | no | none | Optional target keyword; no volume is implied |
| `sections` | integer 3–15 | no | 7 | |
| `words` | integer 300–5000 | no | not set | If set, section word budgets are shown |

- **Task:** Editorial outline (Discipline 5).
- **Risk:** T1.
- **Returns:** `.docx` outline with title options, meta description draft, section headings with purpose, and internal link suggestions if the site crawl exists.

#### 6. `/seo-keywords`
Suggests SEO keywords.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `seed` | text, 2–100 chars | yes | none | |
| `country` | ISO country code | no | brand's country | |
| `language` | ISO language code | no | `en` | |
| `source` | `gsc` \| `provider` \| `autocomplete` | no | first connected source in that order | If none connected, returns only generated patterns, labelled `generated` |
| `limit` | integer 10–200 | no | 50 | |

- **Task:** Keyword discovery (§12.1).
- **Risk:** T0.
- **Needs:** One of the keyword sources. Otherwise see Returns.
- **Returns:** Table with keyword, intent, source, country, language, collected date. Volume and difficulty columns are blank unless the source returned them. Generated modifiers (how-to, near me, cost, pricing, compare, versus, best, top, alternatives, reviews) are marked `generated`.

#### 7. `/meta-description`
Writes SEO titles and meta descriptions.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `url` or `page` | URL on the brand's site, or page title text | one of the two | none | URL is fetched under §9.4 |
| `keyword` | text | no | none | |
| `title_max` | integer 30–70 | no | 60 | |
| `desc_max` | integer 70–180 | no | 155 | |
| `variants` | integer 1–5 | no | 3 | |

- **Task:** SEO titles and descriptions (§11.1).
- **Risk:** T1.
- **Returns:** Each variant with character counts. Any variant over the limit is removed, not trimmed silently.

#### 8. `/ad-copy`
Writes ad copy for one platform.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `platform` | `google` \| `meta` \| `linkedin` \| `tiktok` | yes | none | |
| `objective` | `awareness` \| `leads` \| `sales` | yes | none | |
| `offer` | text | yes | none | Must match a verified brand fact or is flagged as an assumption |
| `variants` | integer 1–10 | no | 3 | |

- **Task:** Ad copy (§11.3).
- **Risk:** T1 (draft only). Creating an ad in a platform is a separate T2/T3 action.
- **Returns:** Headlines and descriptions within that platform's character limits, CTAs from the approved list, and a test recommendation for each variant.

#### 9. `/email-draft`
Writes a professional email.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `purpose` | `welcome` \| `promo` \| `newsletter` \| `reengagement` \| `notice` | yes | none | |
| `segment` | text | no | all subscribers | Segment name only; no personal data is used |
| `offer` | text | no | none | Same verification rule as `/ad-copy` |
| `subjects` | integer 1–5 | no | 3 | |

- **Task:** Email copy (§11.3).
- **Risk:** T1. Sending is a separate T3 action, and bulk sending is T4.
- **Returns:** Subject variants with lengths, preview text, full body, CTA, and an unsubscribe line placeholder that must be filled from the sender's configured footer.

#### 10. `/content-calendar`
Plans content for a period.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `days` | `30` \| `90` | no | `30` | |
| `start` | date | no | next Monday | |
| `platforms` | list from brand's active channels | no | all active | |
| `per_week` | integer 1–14 | no | brand's cadence setting | |

- **Task:** Content calendar (§11.3).
- **Risk:** T1.
- **Returns:** `.csv` and `.docx`. Each row has the 13 fields in the brief (date, brand, platform, pillar, topic, objective, format, caption, creative direction, CTA, status, owner, approval status). Owner and approval status are filled as `unassigned` and `draft`.

#### 11. `/reel-script`
Writes a short-form video script.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `topic` | text | yes | none | |
| `duration` | `15` \| `30` \| `60` (seconds) | no | `30` | Runtime is checked against the scene timings |
| `platform` | `instagram` \| `tiktok` \| `youtube` | no | `instagram` | |
| `hook` | text | no | three hook options generated | |

- **Task:** Video script (§11.1).
- **Risk:** T1.
- **Returns:** Hook options, scene table (time range, shot, on-screen text, voiceover), total runtime check, and caption. No video is rendered; the output is the script and direction only.

#### 12. `/carousel-post`
Writes carousel copy.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `topic` | text | yes | none | |
| `slides` | integer 2–20 | no | 7 | Platform maximum enforced |
| `platform` | `instagram` \| `linkedin` \| `facebook` | no | `instagram` | |

- **Task:** Carousel copy (§11.1).
- **Risk:** T1.
- **Returns:** Exact copy for every slide, a slide-count check, a cover headline, a closing CTA, and design direction per slide.

#### 13. `/hashtag-suggestions`
Suggests hashtags.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `topic` | text | yes | none | |
| `platform` | channel | no | `instagram` | |
| `count` | integer 3–30 | no | 15 | |

- **Task:** Hashtag suggestions (§11.1).
- **Risk:** T0 (no external call).
- **Returns:** Brand's approved hashtags first, then suggested tags grouped as broad, niche and branded. The system cannot verify tag popularity unless a connected source provides it, so no popularity figures are shown. The output says so.

#### 14. `/brand-story`
Writes a brand story.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `length` | `short` (about 100 words) \| `long` (about 600 words) | no | `short` | |
| `audience` | text | no | brand's primary audience | |
| `story` | text | no | none | Founder or origin facts supplied by the user. If absent, only verified facts are used and the gaps are listed. |

- **Task:** Brand story (Discipline 3). New task ID, pending owner confirmation.
- **Risk:** T1.
- **Returns:** Story, plus a list of facts it used (with their verification status) and the gaps it could not fill.

#### 15. `/video-idea`
Generates video concepts.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `goal` | `awareness` \| `engagement` \| `conversion` | yes | none | |
| `platform` | channel | no | `instagram` | |
| `format` | `short` \| `long` | no | `short` | |
| `count` | integer 1–10 | no | 5 | |

- **Task:** Creative direction (Discipline 11). New task ID, pending owner confirmation.
- **Risk:** T1.
- **Returns:** Concepts, each with the goal it serves, a one-paragraph treatment, the key visual, and the reason it fits the brand's pillars.

#### 16. `/competitor-analysis`
Analyses competitors.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `competitors` | list of up to 5 names or domains | yes | none | |
| `channels` | any of `ads`, `site`, `seo`, `social`, `content` | no | `site`, `content` | Ads and social need connected sources |
| `period` | `30d` \| `90d` | no | `30d` | |

- **Task:** Competitor research (§13), using the modules whose sources are connected.
- **Risk:** T0.
- **Needs:** Each channel needs its own source (see §13.2). Unconnected channels return "not connected: <setup>".
- **Returns:** For each finding: source URL, retrieval date, the competitor, the content, the evidence, a confidence value, and the research limitations. A channel with no source returns no findings.

#### 17. `/growth-tips`
Gives general growth advice for a platform.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `platform` | channel | no | `instagram` | |
| `focus` | `reach` \| `engagement` \| `followers` \| `conversions` | no | `engagement` | |
| `count` | integer 3–15 | no | 5 | |
| `brand` | brand | no | none | If set, tips are tailored to the brand's profile; if not, they are general |

- **Task:** General guidance. New task ID, pending owner confirmation.
- **Risk:** T1.
- **Returns:** Tips, each labelled `general guidance` or `brand-specific`, with the reason. No output promises results. Tips that depend on account data say which connected data would confirm them.

#### 18. `/analytics-summary`
Summarises performance.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `period` | `7d` \| `30d` \| `90d` | no | `30d` | |
| `sources` | any of `ga4`, `gsc`, `meta`, `google_ads`, `manual` | no | all connected | `manual` uses figures the user enters with the command |
| `compare` | `yes` \| `no` | no | `yes` | Compares with the previous period of the same length |

- **Task:** Campaign reporting (§11.3).
- **Risk:** T0.
- **Needs:** At least one connected source, or `manual` figures.
- **Returns:** Executive summary, KPI table, trends, wins, losses, anomalies, and next steps. Every figure has its source and date. Any source not connected is listed as "not connected". No figure is estimated.

#### 19. `/strategy-check`
Reviews an existing plan.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `plan` | id of a saved plan, or an uploaded file | yes | none | If absent, the bot lists saved plans as buttons |
| `focus` | `objectives` \| `audience` \| `channels` \| `budget` \| `measurement` | no | all | |

- **Task:** Strategy review (Discipline 1). New task ID, pending owner confirmation.
- **Risk:** T1.
- **Returns:** Checklist. Each item says what the plan does, what is missing, and the exact sentence in the plan it refers to. Items are marked `met`, `partly met`, or `missing`.

#### 20. `/design-prompt`
Writes an image or design prompt.

| Parameter | Type | Required | Default | Rules |
|---|---|---|---|---|
| `asset` | `post` \| `carousel_slide` \| `story` \| `thumbnail` \| `banner` | yes | none | |
| `subject` | text | yes | none | |
| `ratio` | `1:1` \| `4:5` \| `9:16` \| `16:9` | no | from asset | |
| `text` | text | no | none | If given, it is reproduced exactly and checked for length |
| `style` | text | no | brand's visual identity | |

- **Task:** Image-generation prompts and design direction (§11.1).
- **Risk:** T1.
- **Needs:** Brand visual identity (colours as hex, typography, logo rules). Missing elements are listed as assumptions.
- **Returns:** Prompt text, negative prompt, layout direction, colour values from the brand, and text that appears on the image, exactly as supplied.

---

### 12.5 Commands that do external work (not in this list)

These are separate commands, specified here so the boundary is explicit:

| Command | Risk | Requirement |
|---|---|---|
| `/publish` | T3 | Approval row by a human, dry run off, kill switch disengaged, connector healthy |
| `/schedule` | T3 | As `/publish`, plus date and platform limits |
| `/send-email` | T3 (T4 if bulk) | As `/publish`; bulk needs two approvals |
| `/ad-create` | T2 (draft) or T3 (live) | Draft in platform's draft area first |
| `/budget-change` | T3 | Budget gate passes; rollback value stored first |

---

### 12.6 Task template status

The twenty commands bind to task IDs that must come from the owner's 138-task file. Four commands have no matching task in the spec and need new IDs, which must be confirmed by the owner before they are loaded:

- `/content-ideas`
- `/brand-story`
- `/growth-tips`
- `/strategy-check`

Until the task file is supplied, the command parser, validation and task creation can be built and tested, but the bindings are placeholders that are not loaded. The bot reports this clearly rather than running an unbound command.

---

### 12.7 Acceptance tests for commands

| Test | Passes when |
|---|---|
| Parser | Every command parses its documented example; unknown keys are rejected with the valid list |
| Validation | Each out-of-range value is rejected with the exact rule that failed |
| Missing parameters | The bot asks for each missing required parameter, one at a time, and buttons are offered for allowed values |
| Brand isolation | A command for brand A never reads brand B's profile or sources (sentinel test) |
| Idempotency | Re-sending the same Telegram update creates one task |
| Not-connected | `/seo-keywords` (with no source), `/competitor-analysis` (with no channel source) and `/analytics-summary` (with no source) return "not connected" and no figures |
| Metrics honesty | No keyword, hashtag or figure appears without a source; volume and popularity fields are blank when no source returned them |
| Character limits | Each over-limit variant is removed, and the removal is listed |
| Deliverable | Each command saves a deliverable and shows it on Today's Work |
| Long output | Output over 3,500 characters is sent as a `.docx` |
| Risk | No command in this list calls an external write |

---

### 12.8 Command help

`/help` lists every command with a one-line description. `/help <command>` shows its parameters, defaults, and one example. Help text is generated from the same schema as validation, so it cannot drift from the real rules.
