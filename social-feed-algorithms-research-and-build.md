# Social Media Feed Algorithms: Research and Build File

Version 1.0 · Prepared 2026-12-04 · Part A is research. Part B is a build file for a generic feed-ranking engine based on the shared structure.

---

## 0. Status legend and sources

| Tag | Meaning |
|---|---|
| ✅ **Primary** | Read from the platform's own page or code repository. |
| 🟡 **Secondary** | From a third-party analysis. Useful for direction, not for exact numbers. |
| ⚠️ **Unverified** | Claimed somewhere, but not confirmed from a primary source. Do not build on it. |

**Hard limit:** no platform publishes its numeric ranking weights for the live product. The only primary code available (X's For You repository) gives the structure and signal names, but its weight values live in config files that were not read in full. Anyone quoting exact percentages (for example, "a share is worth 3× a like") is guessing or relying on an unverified source.

---

## Part A: Research

### A1. Platform by platform

#### TikTok (For You feed) ✅ Primary: TikTok Newsroom

- **Signals (user interactions):** likes, shares, follows, comments, content the user creates.
- **Signals (video information):** captions, sounds, hashtags.
- **Signals (device and account settings):** language, country, device type. Given lower weight, because users do not set these as preferences.
- **Ranking principle:** each video is ranked by the estimated likelihood that this user will be interested in it.
- **Strong vs weak signals:** TikTok says strong signals count more. Its example: finishing a longer video is strong; sharing a country with the creator is weak.
- **Explicitly not direct factors:** follower count and past high-performing videos.
- **Cold start:** new users pick interest categories. Users who skip get a feed of popular videos, and early likes, comments and replays teach the system quickly.
- **Diversity:** avoids two consecutive videos with the same sound or creator. Duplicate, already-seen and spam content are excluded. Some less-liked videos are deliberately included to test wider appeal.
- **Review gate:** some sensitive reviewed content may be kept out of general feeds, and newly uploaded or under-review videos may be ineligible.
- **User controls:** "Not Interested", hide creator, hide sound, report, follow accounts, explore hashtags and sounds.

#### Instagram (Feed, Explore, Reels) ✅ Primary: Instagram blog (2021 post, with a later 2023 update Instagram mentions)

Instagram says it uses many systems, not one. Each surface ranks differently.

| Surface | Candidates | What it predicts | Main signals |
|---|---|---|---|
| **Feed & Stories** | Recent posts from followed accounts | Chance of spending seconds on it, commenting, liking, resharing, tapping the poster's photo | Post popularity, timing, video length, location; poster's recent interaction rate; your activity; your history with the poster |
| **Explore** | Posts found via your likes, saves, comments, and accounts similar people engage with | Likes, saves, shares | Post popularity (weighted more than in Feed), your history with the poster, your activity |
| **Reels** | Mostly accounts you don't follow | Whether you watch to the end, like it, find it funny, or visit the audio page | Your activity, history with the poster, reel content (audio, visuals, popularity), poster popularity |

- **Diversity rule:** avoids many posts from the same person in a row.
- **Reels exclusions:** low-resolution, watermarked, muted, bordered, mostly-text and political reels are excluded from recommendations.
- **Small-creator effect:** poster popularity is used so smaller creators can still find an audience.
- **User controls:** Close Friends priority, mute without unfollowing, "Not Interested".
- **Instagram's own caveat:** it cannot guarantee any post reaches a set number of followers.
- **Caution:** Instagram's 2021 post says it uses "a variety of algorithms, classifiers, and processes". Newer 2025–2026 claims about exact Reels weights in third-party articles are 🟡/⚠️ and should be checked against Instagram's current help pages.

#### YouTube (Home, Up Next, Search, Shorts) ✅ Primary: YouTube Official Blog

- **Learning source:** continuous learning from more than 80 billion signals, not a fixed formula.
- **Method:** compares viewing habits with those of similar viewers. It does not rely on the user's social network.
- **Signals:**
  - **Clicks:** interest, but supplemented with watch time because clicks can mislead.
  - **Watch time:** which videos you watch and for how long.
  - **Satisfaction surveys:** users rate 1–5 stars; only 4–5 counts as "valued watch time". A model predicts survey answers for users who don't respond.
  - **Engagement:** likes and shares suggest satisfaction; dislikes suggest the opposite. The weight varies by user.
- **Principles that can override engagement:** "responsible recommendations" take priority; borderline content (for example misinformation) is demoted using human-rated authoritativeness judgments scaled by machine learning.
- **Stated goal:** borderline content should make up less than 0.5% of views from recommendations.
- **Fairness:** the system is evaluated across protected groups.
- **Diversity:** aims for variety in topics and formats.
- **User controls:** pause, edit or delete search and watch history.
- **Shorts:** the YouTube Shorts feed is a separate ranking surface; the official blog above covers the main recommendations system only.

#### X (For You timeline) ✅ Primary: `xai-org/x-algorithm` repository (Apache-2.0)

This is the most detailed primary source of the six. It shows the **pipeline structure and the list of predicted actions**. The numeric weights are in config files not fully read here.

**Pipeline (in order):**

1. **Query hydration:** gather the viewer's context: recent engagement sequence (main model input), following list, blocks and mutes, and posts already seen.
2. **Candidate sourcing (parallel):**
   - *In-network:* recent posts from followed accounts (`Thunder`).
   - *Out-of-network:* model-based retrieval (`Phoenix retrieval`), community clustering (`SimClusters`), and popular posts.
3. **Candidate hydration:** adds text, media, author details, account labels, quoted posts, language, engagement counts.
4. **Pre-scoring filters:** drop duplicates; drop posts older than 48 hours (`AgeFilter`); remove the viewer's own posts; remove authors filtered by the social graph; remove already-seen posts; plus others.
5. **Scoring:** a model (`PhoenixScorer`) predicts probabilities for each action; a combiner (`RankingScorer`) turns them into a score; an optional re-ranking service (`VMRanker`) reorders results.
6. **Selection:** top-K by final score (`TopKScoreSelector`).
7. **Post-selection filters:** visibility filtering and conversation de-duplication.

**Predicted actions (the list of what the model learns):**

- **Engagement:** favourite, reply, repost, quote, share, share via DM, share via copy link.
- **Clicks:** post, profile, link, photo expand, video open, quoted post.
- **Attention:** video quality view, dwell, click-dwell time, video continuation seconds, profile visit seconds.
- **Author:** follow author.
- **Negative:** not interested, mute author, block author, report, not dwelled.

**Score formula (as stated in the repo's documentation):** `Final Score = Σ (weight_i × P(action_i))`. Positive actions have positive weights; negative actions have negative weights. Weights scale **predicted probabilities, not raw counts**.

**Three adjustments after the weighted sum:**

- **Author diversity:** later posts from the same author are decayed, down to a floor.
- **Out-of-network discount:** lowers scores for out-of-network posts, and for replies and reposts from followed accounts.
- **New-author boost:** lifts posts from authors with few impressions.

**Licence:** Apache-2.0. This means you may reuse the structure, subject to its terms.

**What to take from it:** the design pattern (retrieve many candidates, predict many actions, combine with weights, then apply diversity rules). **Do not** take the weight values from third-party articles; they are ⚠️ unverified.

#### LinkedIn (main feed) 🟡 Secondary: LinkedIn Engineering team page (primary page, partly read)

- **Candidate sources (first-pass rankers):** each source scores its own inventory and passes its top results on. Sources include job recommendations, news, connection updates and shares, "People You May Know", sponsored updates, and news about followed companies.
- **Stages:** a **second-pass ranker** merges all sources into one personalised list; a **reranker** adjusts it into the final feed.
- **Signals:** implicit feedback (clicks, likes, comments, shares, time viewed). LinkedIn says it uses no explicit ratings.
- **Social graph:** content that connections shared, liked or commented on is treated as more relevant.
- **Profile data:** interests, skills and background are used, on the basis that members have an incentive to keep profiles accurate.
- **Stated goals:** relevance to a member's profession and career; engaging sessions rather than long scrolling; career and networking value.
- **Not verified:** the exact penalty for external links and the "depth" score that third-party articles describe. Both are ⚠️ unverified. Test them with your own accounts before advising clients.

#### Facebook (News Feed) ⚠️ Unverified in this research

Primary Meta pages returned no ranking text when fetched (the pages were blocked or empty). Known public material (from older Meta posts, not re-read here) describes ranking by who posted, content type, engagement and user feedback. Treat any specific Facebook claim as ⚠️ until you read Meta's Transparency Center page directly in a browser.

---

### A2. Cross-platform synthesis

#### Shared pipeline (every major feed)

```
  Retrieve many candidates  →  Enrich  →  Filter  →  Predict actions  →  Combine  →  Diversify  →  Select top N
  (follows + discovery)       (metadata)  (age, seen,  (watch, like,       (weighted   (author,     (what the
                                           blocked,    share, hide,         sum)        topic,       user sees)
                                           spam)       report)                          format)
```

#### Signal families (common across platforms)

| Family | Examples | Strength |
|---|---|---|
| **Attention** | Watch time, completion, dwell, rewatch, video continuation | Strongest across TikTok, YouTube, X, Instagram Reels |
| **Explicit positive** | Share, save, follow, comment, reply, quote | Strong; X separates them into individual predicted actions |
| **Light positive** | Like, tap profile, click link, photo expand | Weaker; easy to give, less informative |
| **Relationship** | Past interactions with the creator, followed accounts, connections | Strong on Instagram, LinkedIn, X in-network |
| **Content features** | Captions, sounds, hashtags, audio, visuals, length, language | Used for matching; TikTok and Instagram state this explicitly |
| **Negative feedback** | Not interested, hide, mute, block, report, "not dwelled" | Strong penalty; X treats these as negative weights |
| **Quality and safety** | Borderline demotion, reviewed-content gates, Reels format rules | Hard gates or demotions, not weights |

#### Shared adjustments (after scoring)

- **Repetition control:** avoid repeated creator or sound back-to-back (TikTok, Instagram, X author decay).
- **Age decay:** older posts lose eligibility or score (X 48-hour filter).
- **Exploration:** a share of the feed is out-of-network or unfamiliar, to find new interests (TikTok, YouTube, X out-of-network discount).
- **Small-creator boost:** new or low-impression authors get a lift (X new-author boost; Instagram poster popularity).

---

### A3. Common myths vs what the platforms say

| Claim often heard | What the source says | Status |
|---|---|---|
| "Follower count decides reach" | TikTok: follower count is not a direct factor | ✅ TikTok |
| "Post fresh content or it dies" | X filters posts older than 48 hours from candidacy | ✅ X repo |
| "Shares are worth a fixed multiple of likes" | X weights predicted probabilities; exact values not in the read sources | ⚠️ Unverified multiples |
| "Instagram guarantees reach if you post" | Instagram says it cannot guarantee any post reaches a set number of followers | ✅ Instagram |
| "Hashtags boost reach" | Hashtags are listed as content features; no source says they are a major lever | 🟡 Weak evidence |
| "External links are penalised on LinkedIn" | Plausible, but not confirmed in the primary page read | ⚠️ Unverified |
| "Ten-second hooks always win" | Completion and dwell are strong signals on several platforms; a fixed hook length is not stated anywhere | ⚠️ Overgeneralised |
| "Engagement pods help" | Platforms treat coordinated or inauthentic engagement as spam. Not a reliable strategy | 🟡 Policy-risk |

---

### A4. What this means for strategy (plain English)

1. **Watch time and completion matter most** on video platforms, but only for the people who watch. Hooking the right audience beats hooking everyone.
2. **Negative feedback is expensive.** A "not interested" from a viewer can cost more reach than a like earns.
3. **Relationship builds distribution** on Instagram, LinkedIn and X's following feed. Consistent reply and comment activity with a niche audience compounds.
4. **Topic consistency** helps the system learn who to show content to (TikTok and YouTube both learn from interest patterns).
5. **Quality gates are hard.** Low-resolution, watermarked, repurposed-without-change or borderline content can be excluded regardless of engagement.
6. **Measure with your own tests,** not someone else's weights. Use A/B posts with one variable changed.

---

## Part B: Build file: FeedForge (generic feed-ranking engine)

### B0. What you are building and what you are not

**Building:** a self-hosted engine that takes a set of posts and a viewer, retrieves candidates, predicts action probabilities, combines them with weights you choose, applies diversity and safety rules, and returns a ranked list. It also evaluates ranking quality offline.

**Not building:**
- A copy of any platform's live ranking or its weights. Those are private and not reproduced here.
- A tool to manipulate engagement on real platforms (fake likes, pods, bot accounts). That is fraud and violates every platform's terms.
- Scraping of private feeds or personal data from real users.

**Use cases:**
- Teaching and demos (show how ranking works).
- Testing your own content feed or community app.
- Evaluating recommendation changes offline before shipping them.

### B1. Architecture (visual)

```
   Events (views, dwell, likes, hides)
            │
            ▼
  ┌────────────────────┐      ┌──────────────────────┐
  │ Event store        │─────▶│ Feature builder      │
  │ (SQLite/Postgres)  │      │ (viewer + post feats)│
  └─────────┬──────────┘      └──────────┬───────────┘
            │                            │
            ▼                            ▼
  ┌────────────────────┐      ┌──────────────────────┐
  │ Candidate sources  │─────▶│ Action predictor     │
  │ following, topic,  │      │ (model; pluggable)   │
  │ trending, new-author│     └──────────┬───────────┘
  └────────────────────┘                 │ P(action)
                                         ▼
                              ┌──────────────────────┐
                              │ Weighted combiner    │
                              │ Σ w_i × P_i          │
                              └──────────┬───────────┘
                                         ▼
                              ┌──────────────────────┐
                              │ Diversity & safety   │
                              │ author decay, topic  │
                              │ spread, age, blocks  │
                              └──────────┬───────────┘
                                         ▼
                              ┌──────────────────────┐
                              │ Selector (top N)     │
                              │ + explanation log    │
                              └──────────────────────┘
                                         │
                                         ▼
                                  Ranked feed + logs
                                         │
                                         ▼
                          Offline evaluation & A/B harness
```

### B2. Repository layout

```
feedforge/
├── README.md
├── pyproject.toml
├── .env.example
├── config/
│   ├── weights.yaml            # your weights (start with the defaults below)
│   ├── filters.yaml            # age, safety, block rules
│   └── diversity.yaml          # decay and spread rules
├── feedforge/
│   ├── __init__.py
│   ├── models.py               # dataclasses: Viewer, Post, Candidate, Score
│   ├── events.py               # event schema and writer
│   ├── features.py             # feature builder
│   ├── sources/
│   │   ├── following.py        # in-network candidates
│   │   ├── topic.py            # interest-based candidates
│   │   ├── trending.py         # popular posts (cold start)
│   │   └── new_authors.py      # low-impression authors (boost pool)
│   ├── predictors/
│   │   ├── base.py             # interface
│   │   ├── heuristic.py        # rule-based baseline (no ML needed)
│   │   └── logistic.py         # simple trained model (optional)
│   ├── combine.py              # weighted sum
│   ├── diversity.py            # author decay, topic spread
│   ├── filters.py              # age, seen, blocked, safety gates
│   ├── rank.py                 # pipeline orchestration
│   └── explain.py              # per-post score breakdown
├── eval/
│   ├── offline_eval.py         # NDCG, diversity, calibration
│   ├── ab_harness.py           # random-assignment experiment runner
│   └── datasets/               # synthetic or consented data only
├── api/
│   └── server.py               # FastAPI: /feed, /event, /explain
├── tests/
│   ├── test_combine.py
│   ├── test_diversity.py
│   ├── test_filters.py
│   └── test_rank_pipeline.py
└── docs/
    ├── licences.md
    └── decisions.md            # every weight change, with reason and date
```

### B3. Data model

| Table | Columns (key ones) | Notes |
|---|---|---|
| `viewers` | id, created_at, locale, interests (JSON) | Interests set explicitly by the user at onboarding |
| `authors` | id, created_at, follower_count, impression_30d | Used by new-author boost |
| `posts` | id, author_id, created_at, text, media_type, duration_s, language, topic_tags (JSON), is_reviewed, is_removed | Gates use `is_reviewed` and `is_removed` |
| `events` | id, ts, viewer_id, post_id, action, value (e.g. dwell seconds), session_id | Actions listed in B4 |
| `follows` | viewer_id, author_id, ts | In-network source |
| `blocks` | viewer_id, author_id or post_id, ts | Hard filter |
| `feed_impressions` | id, ts, viewer_id, post_id, rank, final_score, explain_json, experiment_arm | Needed for offline evaluation |

**Retention:** raw events 90 days; aggregated features 2 years; experiment data 1 year. Delete on user request.

### B4. Event actions (the predicted set)

Mirror the structure of the public X list, with your own names and only what you can measure:

| Group | Actions | How to measure |
|---|---|---|
| Positive engagement | `like`, `comment`, `share`, `save`, `follow_author` | Explicit taps |
| Clicks | `open_post`, `open_profile`, `open_link` | Taps |
| Attention | `dwell_s`, `completion_pct`, `rewatch` | Client timers |
| Negative | `hide`, `not_interested`, `mute_author`, `block_author`, `report` | Explicit taps |
| Implicit negative | `skip_under_1s` | Client timer; use carefully (it is noisy) |

### B5. Default weights (starting point, your own values)

These are **your starting values, not any platform's**. Change them with a logged decision in `docs/decisions.md`.

```yaml
# config/weights.yaml
# Score = sum over actions of weight * P(action)
# Positive weights reward; negative weights penalise.
version: 1
weights:
  completion_pct:   3.0    # strongest attention signal (scale: P(completion) x 3)
  dwell_s:          1.5
  rewatch:          2.0
  share:            2.5
  save:             2.0
  comment:          2.0
  follow_author:    3.0
  like:             1.0
  open_post:        0.5
  open_profile:     0.5
  open_link:        0.5
  not_interested:  -6.0    # strong penalty
  mute_author:     -8.0
  block_author:   -10.0
  report:         -10.0
  hide:            -6.0
  skip_under_1s:   -0.5    # noisy; keep small
normalise_dwell_seconds_cap: 60   # cap dwell so one long idle doesn't dominate
```

**Why these shapes:** completion and dwell are weighted highest because they reflect attention; negative actions are weighted at least as strongly as positives because they are costly to users. These are design choices, not measured truths. Tune them against your own data.

### B6. Filters (hard gates, applied before scoring)

```yaml
# config/filters.yaml
max_post_age_hours: 48          # matches the 48-hour rule seen in X's public code
drop_if:
  - post.is_removed == true
  - post.id in viewer.seen_recent     # e.g. last 200 posts
  - post.author_id in viewer.blocked_authors
  - post.author_id == viewer.id       # no self-posts in own feed
  - post.is_reviewed == false and post.author_id not in viewer.following  # new or under-review content stays out of discovery
require_min_quality:
  - post.media_type != "text_only_low_effort" or post.author_id in viewer.following
  - post.language in viewer.accepted_languages
```

### B7. Diversity rules (after scoring)

```yaml
# config/diversity.yaml
author_decay:
  # k-th post from the same author in one feed gets score multiplied by decay^(k-1)
  decay: 0.7
  floor: 0.2
out_of_network_discount: 0.85       # multiply scores of non-followed authors
new_author_boost:
  impression_threshold_30d: 500     # below this, the author is "new" for boost purposes
  multiplier: 1.15
topic_spread:
  max_consecutive_same_topic: 2
  max_share_of_feed_one_topic: 0.4
```

**Why these exist:** without them, one prolific author or topic floods the feed, and new creators never get tested. These are standard ranking hygiene and appear in some form on every platform reviewed in Part A.

### B8. Python skeleton (core pipeline)

```python
# feedforge/rank.py
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Protocol

@dataclass
class Post:
    id: str
    author_id: str
    age_hours: float
    topic_tags: list[str]
    media_type: str
    is_reviewed: bool
    is_removed: bool
    author_impressions_30d: int = 0

@dataclass
class Viewer:
    id: str
    following: set[str]
    blocked_authors: set[str]
    seen_recent: set[str]
    interests: set[str]
    accepted_languages: set[str] = field(default_factory=lambda: {"en"})

@dataclass
class Candidate:
    post: Post
    source: str                       # "following" | "topic" | "trending" | "new_author"
    probs: dict[str, float] = field(default_factory=dict)   # action -> P(action)
    score: float = 0.0
    explain: dict[str, float] = field(default_factory=dict)

class Predictor(Protocol):
    def predict(self, viewer: Viewer, post: Post) -> dict[str, float]: ...

def passes_filters(v: Viewer, p: Post, cfg: dict) -> bool:
    if p.is_removed:
        return False
    if p.id in v.seen_recent:
        return False
    if p.author_id in v.blocked_authors or p.author_id == v.id:
        return False
    if p.age_hours > cfg["max_post_age_hours"]:
        return False
    if not p.is_reviewed and p.author_id not in v.following:
        return False
    return True

def combine(probs: dict[str, float], weights: dict[str, float], cap_dwell: float) -> tuple[float, dict[str, float]]:
    total, parts = 0.0, {}
    for action, w in weights.items():
        p = probs.get(action, 0.0)
        if action == "dwell_s":
            p = min(p, cap_dwell) / cap_dwell          # normalise to 0..1
        contrib = w * p
        parts[action] = contrib
        total += contrib
    return total, parts

def apply_author_decay(ranked: list[Candidate], decay: float, floor: float) -> list[Candidate]:
    seen: dict[str, int] = {}
    for c in ranked:
        k = seen.get(c.post.author_id, 0)
        c.score *= max(decay ** k, floor)
        seen[c.post.author_id] = k + 1
    return sorted(ranked, key=lambda c: c.score, reverse=True)

def rank_feed(
    viewer: Viewer,
    candidates: list[Candidate],
    predictor: Predictor,
    weights: dict[str, float],
    filters_cfg: dict,
    diversity_cfg: dict,
    cap_dwell: float,
    top_n: int = 30,
) -> list[Candidate]:
    # 1. Filter
    eligible = [c for c in candidates if passes_filters(viewer, c.post, filters_cfg)]

    # 2. Predict + combine
    for c in eligible:
        c.probs = predictor.predict(viewer, c.post)
        c.score, c.explain = combine(c.probs, weights, cap_dwell)
        if c.source != "following":
            c.score *= diversity_cfg["out_of_network_discount"]
        if c.post.author_impressions_30d < diversity_cfg["new_author_boost"]["impression_threshold_30d"]:
            c.score *= diversity_cfg["new_author_boost"]["multiplier"]

    # 3. Diversify
    ranked = sorted(eligible, key=lambda c: c.score, reverse=True)
    ranked = apply_author_decay(
        ranked,
        decay=diversity_cfg["author_decay"]["decay"],
        floor=diversity_cfg["author_decay"]["floor"],
    )

    # 4. Select
    return ranked[:top_n]
```

**Heuristic predictor (no ML needed for a first version):**

```python
# feedforge/predictors/heuristic.py
class HeuristicPredictor:
    """Rough P(action) from simple features. Replace with a trained model later."""
    def predict(self, viewer, post):
        topic_match = len(set(post.topic_tags) & viewer.interests) / max(1, len(post.topic_tags))
        follow = 1.0 if post.author_id in viewer.following else 0.0
        fresh = max(0.0, 1.0 - post.age_hours / 48.0)
        return {
            "completion_pct": 0.2 + 0.5 * topic_match,
            "dwell_s": 20.0 * topic_match + 5.0 * follow,
            "like": 0.05 + 0.2 * topic_match + 0.1 * follow,
            "share": 0.01 + 0.05 * topic_match,
            "follow_author": 0.01 * (1 - follow),
            "not_interested": 0.02 * (1 - topic_match),
            "hide": 0.01 * (1 - topic_match),
            "report": 0.001,
            "mute_author": 0.002,
            "block_author": 0.001,
        }
```

### B9. Explanation log (required for debugging and for users)

Every ranked item stores its breakdown:

```json
{
  "post_id": "p_1842",
  "source": "topic",
  "final_score": 1.94,
  "parts": {"completion_pct": 1.12, "dwell_s": 0.41, "like": 0.22, "not_interested": -0.07},
  "adjustments": {"out_of_network_discount": 0.85, "author_decay_position_2": 0.7},
  "arm": "control"
}
```

If you cannot explain why a post ranked where it did, you cannot debug it or defend it to a user.

### B10. API surface

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/feed/{viewer_id}?n=30` | Return the ranked feed |
| `POST` | `/event` | Write an interaction event (batched) |
| `GET` | `/explain/{viewer_id}/{post_id}` | Return the score breakdown for one item |
| `POST` | `/viewer/{id}/interests` | Set explicit interests (onboarding) |
| `POST` | `/viewer/{id}/block` | Block author or post (hard filter) |

Auth: per-user API token. Rate-limit `/event` to prevent event flooding.

### B11. Evaluation (offline first, then live)

**Offline metrics** (computed on held-out events, not on live users):

| Metric | What it tells you | Target (your starting point) |
|---|---|---|
| NDCG@10 vs held-out engagement | Ranking quality | Improve on the heuristic baseline by ≥ 10% |
| Negative-action rate in top 10 | Whether the feed annoys people | Lower than baseline |
| Author concentration (top author share of top 30) | Diversity | ≤ 0.25 |
| Topic concentration (top topic share) | Diversity | ≤ `max_share_of_feed_one_topic` |
| Calibration (predicted vs observed P(like)) | Are probabilities honest | Within 0.02 in each bin |
| New-author exposure rate | Whether small creators get tested | Non-zero for every new-author cohort |

**Online (A/B):** random assignment by viewer ID hash; pre-register the primary metric (for example, completion rate) and two guardrails (negative-action rate and session length). Run for at least two full weeks to cover weekday and weekend patterns. Do not stop early on a single good day.

**Do not optimise a single metric alone.** A feed tuned only for clicks becomes clickbait; one tuned only for negative actions becomes bland. Always pair a growth metric with a guardrail.

### B12. Safety and fairness controls

1. **Reviewed-content gate:** new or flagged posts can enter the network only through followed relationships until reviewed.
2. **Borderline demotion:** a classifier flags borderline content; it is demoted (score × 0.5 by default), not removed, and the flag is logged.
3. **Hard removals:** illegal or policy-violating content is removed, not down-ranked.
4. **Fairness check:** evaluate exposure rates across creator groups (language, region, follower band) monthly. Investigate any group with less than half the average exposure.
5. **User controls must work:** "not interested", mute and block are hard filters or strong penalties, applied immediately, not at the next batch.
6. **Transparency:** users can see why a post appeared ("because you follow X" or "because you're interested in Y"). If you serve users in the EU, check the Digital Services Act recommender-transparency duties for your platform's size and status (confirm with a qualified adviser).

### B13. Privacy

- Store only the events you need for ranking; drop raw events after the retention window (B3).
- No cross-site tracking. No sale or sharing of viewer data.
- Viewers can export and delete their events.
- Use aggregated features where possible; avoid sensitive attributes (health, religion, sexuality, political views) as ranking inputs unless the user explicitly sets them as interests and you have a clear purpose and consent.

### B14. Deployment (minimal)

```yaml
# docker-compose.yml (sketch)
services:
  feedforge-api:
    build: .
    env_file: .env
    ports: ["127.0.0.1:8000:8000"]   # local only; put behind a proxy if public
    volumes: ["./data:/app/data"]
    restart: unless-stopped
  feedforge-worker:
    build: .
    command: python -m feedforge.worker   # batches events, computes features nightly
    env_file: .env
    volumes: ["./data:/app/data"]
    restart: unless-stopped
```

Start small: one API process, SQLite, one worker. Move to Postgres only when event volume requires it.

### B15. Milestones

| Week | Milestone | Gate |
|---|---|---|
| 1 | Data models, event writer, filters, heuristic predictor | Unit tests pass for filters and combiner |
| 2 | Candidate sources (following, topic, trending, new-author) | A feed for 10 synthetic viewers returns in under 200 ms |
| 3 | Diversity rules and explanation log | Author concentration and topic concentration within targets on synthetic data |
| 4 | API and explain endpoint | `/feed`, `/event`, `/explain` work end to end |
| 5 | Offline evaluation with synthetic data | Dashboard shows all B11 metrics |
| 6 | Trained predictor (logistic) replaces heuristic | Beats heuristic on NDCG@10 offline; calibration within tolerance |
| 7 | Safety gates and user controls | Block and mute take effect in the next request, verified by test |
| 8 | A/B harness and pre-registration template | First experiment dry run completes with correct assignment |

### B16. Test plan (must-pass before any real users)

- **Unit:** combiner math matches hand-calculated examples; decay floors correctly; filters drop each rule's case.
- **Property:** no post from a blocked author ever appears in the feed; no removed post ever appears; author decay never increases a score.
- **Regression:** a fixed synthetic dataset produces a fixed ranking (snapshot test). Any change must be intentional and logged.
- **Load:** 1,000 viewers, 100,000 candidates; p95 feed latency under 500 ms.
- **Fairness:** exposure report generated on every run.

### B17. Licences and reuse

- Any code adapted from X's Apache-2.0 repository must keep its licence notice and attribution.
- Do not copy weight values from third-party articles without verification.
- Record every external component in `docs/licences.md` (same practice as the SEO platform build).

### B18. Checklist before launch

- [ ] Filters, diversity and safety gates each have tests.
- [ ] All weights are in `config/weights.yaml` with a line in `docs/decisions.md`.
- [ ] Offline evaluation includes at least one guardrail metric.
- [ ] Explanation log is written for every ranked item.
- [ ] User controls (not interested, mute, block) take effect immediately.
- [ ] Retention and deletion work and are tested.
- [ ] Transparency text for users is written and reviewed.
- [ ] A/B experiment is pre-registered before it starts.

---

## Part C: Sources

**Primary (read directly):**
- TikTok, "How TikTok recommends videos for you": https://newsroom.tiktok.com/how-tiktok-recommends-videos-for-you
- Instagram, "Shedding more light on how Instagram works": https://about.instagram.com/blog/announcements/shedding-more-light-on-how-instagram-works
- YouTube, "On YouTube's recommendation system": https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/
- X, `xai-org/x-algorithm` (Apache-2.0): https://github.com/xai-org/x-algorithm
- LinkedIn Engineering, Feed team page: https://engineering.linkedin.com/teams/data/artificial-intelligence/feed

**Primary, not readable in this research (blocked or empty):**
- LinkedIn help page on feed ranking
- Facebook help page and Meta Transparency Center feed page (https://transparency.meta.com/features/explaining-ranking/fb-feed/)
- LinkedIn Engineering post on LLM-based feed (https://engineering.linkedin.com/blog/2024/linkedins-feed-powered-by-llms)

**Secondary (search results only, not read; use for leads, not facts):**
- Multiple 2026 third-party algorithm guides for TikTok, Instagram, YouTube, X, LinkedIn and Facebook surfaced in search. Their specific weights and percentages were not verified and are not used in this file.

---

## Part D: Summary

- Every major feed follows the same shape: **retrieve → filter → predict actions → combine → diversify → select**.
- Attention (watch time and completion) and negative feedback are the signals platforms describe most consistently.
- X's public repository is the only primary source with the full pipeline and action list. Its weight values are not reproduced here.
- Several popular claims (exact weights, specific penalties, fixed hook lengths) are unverified and should not drive client strategy without your own testing.
- FeedForge gives you a working, testable engine with your own weights, diversity rules, safety gates and offline evaluation. It is a teaching and testing tool, not a copy of any platform, and it must not be used to manipulate engagement on real platforms.
