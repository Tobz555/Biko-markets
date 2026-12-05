"""Marketing commands: parse, validate, bind to tasks, invoke (COMMANDS_SPEC Part 12).

Each command is a parameterised task invocation. A command runs only when it is
bound to a task template that is actually loaded from the owner's library. An
unbound command is reported as ``not_bound`` and creates nothing.

Binding states:
    bound                   task ID bound and the template exists and is active
    provisional             a new ID was assigned for a command with no library task;
                            it runs only after the owner confirms it and the template is loaded
    pending_task_library    the spec maps this command to a library task; the file is not loaded

Parameters that need the brand profile (channels, pillars, tone, approved CTAs,
verified offers) are accepted as typed but listed as ``unchecked`` in the result.
They are not validated against the brand here, because the brand registry is not built.
"""

from __future__ import annotations

import re
import shlex
import sqlite3
from dataclasses import dataclass, field
from datetime import date
from typing import Any

from app.work import ids, state
from app.work.store import audit, iso, transaction, utc_now
from datetime import datetime

KINDS = ("text", "int", "enum", "enum_list", "amount", "date", "brand", "list_text")
AMOUNT = re.compile(r"^\d+(\.\d{1,2})?\s?[A-Z]{3}$")


@dataclass(frozen=True)
class Param:
    name: str
    kind: str
    required: bool = False
    default: Any = None
    choices: tuple[str, ...] = ()
    minimum: int | None = None
    maximum: int | None = None
    min_len: int | None = None
    max_len: int | None = None
    needs_brand_profile: bool = False

    def __post_init__(self) -> None:
        if self.kind not in KINDS:
            raise ValueError(f"unknown kind {self.kind!r} for {self.name}")


@dataclass(frozen=True)
class Command:
    name: str
    number: int
    summary: str
    risk: str
    params: tuple[Param, ...]
    one_of: tuple[str, ...] = ()  # at least one of these parameters must be given
    brand_optional: bool = False
    new_discipline: int | None = None  # set only for commands with no library task yet


def _p(name: str, kind: str, **kw: Any) -> Param:
    return Param(name, kind, **kw)


PLATFORMS_SOCIAL = ("instagram", "facebook", "linkedin", "x", "tiktok", "threads")

COMMANDS: tuple[Command, ...] = (
    Command("marketing-plan", 1, "Complete digital marketing plan for a brand", "T1", (
        _p("objective", "enum", required=True, choices=("awareness", "leads", "sales", "retention")),
        _p("period", "enum", default="90d", choices=("30d", "90d", "12m")),
        _p("budget", "amount"),
        _p("channels", "enum_list", needs_brand_profile=True),
    )),
    Command("content-ideas", 2, "Numbered content ideas by pillar and platform", "T1", (
        _p("count", "int", default=10, minimum=1, maximum=50),
        _p("pillar", "text", needs_brand_profile=True),
        _p("platform", "text", needs_brand_profile=True),
    ), new_discipline=5),
    Command("social-post", 3, "Copy-ready post for one platform", "T1", (
        _p("platform", "enum", required=True, choices=PLATFORMS_SOCIAL),
        _p("topic", "text", required=True, min_len=3, max_len=300),
        _p("tone", "text", needs_brand_profile=True),
        _p("cta", "text", needs_brand_profile=True),
        _p("length", "enum", default="medium", choices=("short", "medium", "long")),
    )),
    Command("caption-gen", 4, "Several captions for one topic or source", "T1", (
        _p("platform", "enum", required=True, choices=PLATFORMS_SOCIAL),
        _p("topic", "text", required=True, min_len=1, max_len=300),
        _p("count", "int", default=5, minimum=1, maximum=20),
        _p("hashtags", "enum", default="yes", choices=("yes", "no")),
    )),
    Command("blog-outline", 5, "Blog outline with headings and purpose", "T1", (
        _p("topic", "text", required=True, min_len=1, max_len=300),
        _p("keyword", "text", max_len=100),
        _p("sections", "int", default=7, minimum=3, maximum=15),
        _p("words", "int", minimum=300, maximum=5000),
    )),
    Command("seo-keywords", 6, "Keyword suggestions with source labels", "T0", (
        _p("seed", "text", required=True, min_len=2, max_len=100),
        _p("country", "text", needs_brand_profile=True),
        _p("language", "text", default="en"),
        _p("source", "enum", choices=("gsc", "provider", "autocomplete")),
        _p("limit", "int", default=50, minimum=10, maximum=200),
    )),
    Command("meta-description", 7, "SEO titles and meta descriptions", "T1", (
        _p("url", "text", max_len=2048),
        _p("page", "text", max_len=300),
        _p("keyword", "text", max_len=100),
        _p("title_max", "int", default=60, minimum=30, maximum=70),
        _p("desc_max", "int", default=155, minimum=70, maximum=180),
        _p("variants", "int", default=3, minimum=1, maximum=5),
    ), one_of=("url", "page")),
    Command("ad-copy", 8, "Ad copy for one platform (draft only)", "T1", (
        _p("platform", "enum", required=True, choices=("google", "meta", "linkedin", "tiktok")),
        _p("objective", "enum", required=True, choices=("awareness", "leads", "sales")),
        _p("offer", "text", required=True, min_len=1, max_len=300, needs_brand_profile=True),
        _p("variants", "int", default=3, minimum=1, maximum=10),
    )),
    Command("email-draft", 9, "Professional email draft (sending is a separate T3 action)", "T1", (
        _p("purpose", "enum", required=True, choices=("welcome", "promo", "newsletter", "reengagement", "notice")),
        _p("segment", "text", max_len=100),
        _p("offer", "text", max_len=300, needs_brand_profile=True),
        _p("subjects", "int", default=3, minimum=1, maximum=5),
    )),
    Command("content-calendar", 10, "Content calendar, as CSV and DOCX", "T1", (
        _p("days", "enum", default="30", choices=("30", "90")),
        _p("start", "date"),
        _p("platforms", "enum_list", needs_brand_profile=True),
        _p("per_week", "int", minimum=1, maximum=14, needs_brand_profile=True),
    )),
    Command("reel-script", 11, "Short-form video script with scene table", "T1", (
        _p("topic", "text", required=True, min_len=1, max_len=300),
        _p("duration", "enum", default="30", choices=("15", "30", "60")),
        _p("platform", "enum", default="instagram", choices=("instagram", "tiktok", "youtube")),
        _p("hook", "text", max_len=300),
    )),
    Command("carousel-post", 12, "Carousel copy, slide by slide", "T1", (
        _p("topic", "text", required=True, min_len=1, max_len=300),
        _p("slides", "int", default=7, minimum=2, maximum=20),
        _p("platform", "enum", default="instagram", choices=("instagram", "linkedin", "facebook")),
    )),
    Command("hashtag-suggestions", 13, "Hashtags: approved first, then suggested", "T0", (
        _p("topic", "text", required=True, min_len=1, max_len=300),
        _p("platform", "text", default="instagram", needs_brand_profile=True),
        _p("count", "int", default=15, minimum=3, maximum=30),
    )),
    Command("brand-story", 14, "Brand story from verified facts and supplied origin", "T1", (
        _p("length", "enum", default="short", choices=("short", "long")),
        _p("audience", "text", max_len=200),
        _p("story", "text", max_len=2000),
    ), new_discipline=3),
    Command("video-idea", 15, "Video concepts with treatment and key visual", "T1", (
        _p("goal", "enum", required=True, choices=("awareness", "engagement", "conversion")),
        _p("platform", "text", default="instagram"),
        _p("format", "enum", default="short", choices=("short", "long")),
        _p("count", "int", default=5, minimum=1, maximum=10),
    )),
    Command("competitor-analysis", 16, "Competitor findings from connected sources only", "T0", (
        _p("competitors", "list_text", required=True),
        _p("channels", "enum_list", default="site,content", choices=("ads", "site", "seo", "social", "content")),
        _p("period", "enum", default="30d", choices=("30d", "90d")),
    )),
    Command("growth-tips", 17, "General growth advice, labelled general or brand-specific", "T1", (
        _p("platform", "text", default="instagram"),
        _p("focus", "enum", default="engagement", choices=("reach", "engagement", "followers", "conversions")),
        _p("count", "int", default=5, minimum=3, maximum=15),
    ), brand_optional=True, new_discipline=1),
    Command("analytics-summary", 18, "Performance summary from connected sources", "T0", (
        _p("period", "enum", default="30d", choices=("7d", "30d", "90d")),
        _p("sources", "enum_list", choices=("ga4", "gsc", "meta", "google_ads", "manual")),
        _p("compare", "enum", default="yes", choices=("yes", "no")),
    )),
    Command("strategy-check", 19, "Checklist review of a saved plan", "T1", (
        _p("plan", "text", required=True, min_len=1, max_len=300),
        _p("focus", "enum", choices=("objectives", "audience", "channels", "budget", "measurement")),
    ), new_discipline=1),
    Command("design-prompt", 20, "Image or design prompt with exact on-image text", "T1", (
        _p("asset", "enum", required=True, choices=("post", "carousel_slide", "story", "thumbnail", "banner")),
        _p("subject", "text", required=True, min_len=1, max_len=300),
        _p("ratio", "enum", choices=("1:1", "4:5", "9:16", "16:9")),
        _p("text", "text", max_len=300),
        _p("style", "text", max_len=300),
    )),
)

COMMON: tuple[Param, ...] = (
    _p("brand", "brand", required=True),
    _p("lang", "enum", default="en", choices=("en",)),
    _p("note", "text", max_len=500),
)

BY_NAME: dict[str, Command] = {command.name: command for command in COMMANDS}


def _all_params(command: Command) -> tuple[Param, ...]:
    common = tuple(
        Param(p.name, p.kind, required=(False if command.brand_optional and p.name == "brand" else p.required),
              default=p.default, choices=p.choices, max_len=p.max_len)
        for p in COMMON
    )
    return common + command.params


@dataclass
class Parsed:
    command: Command | None
    values: dict[str, Any] = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)
    missing: list[str] = field(default_factory=list)
    unchecked: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return self.command is not None and not self.errors and not self.missing


def _check_one(param: Param, raw: str) -> tuple[Any, str | None]:
    value = raw.strip()
    if param.kind == "text" or param.kind == "brand" and not value.isdigit():
        if param.min_len is not None and len(value) < param.min_len:
            return None, f"{param.name} must be at least {param.min_len} characters"
        if param.max_len is not None and len(value) > param.max_len:
            return None, f"{param.name} must be at most {param.max_len} characters, got {len(value)}"
        return value, None
    if param.kind == "brand":
        return int(value), None
    if param.kind in ("int",):
        if not re.fullmatch(r"-?\d+", value):
            return None, f"{param.name} must be a whole number"
        number = int(value)
        if param.minimum is not None and number < param.minimum:
            return None, f"{param.name} must be at least {param.minimum}"
        if param.maximum is not None and number > param.maximum:
            return None, f"{param.name} must be at most {param.maximum}"
        return number, None
    if param.kind == "enum":
        if value not in param.choices:
            return None, f"{param.name} must be one of: {', '.join(param.choices)}"
        return value, None
    if param.kind == "enum_list":
        items = [item.strip() for item in value.split(",") if item.strip()]
        if not items:
            return None, f"{param.name} needs at least one value"
        if param.choices:
            bad = [item for item in items if item not in param.choices]
            if bad:
                return None, f"{param.name} has unknown values {bad}; allowed: {', '.join(param.choices)}"
        return items, None
    if param.kind == "list_text":
        items = [item.strip() for item in value.split(",") if item.strip()]
        if not 1 <= len(items) <= 5:
            return None, f"{param.name} takes 1 to 5 names or domains, got {len(items)}"
        return items, None
    if param.kind == "amount":
        if not AMOUNT.match(value):
            return None, f"{param.name} must look like 50000 KES (amount then 3-letter currency)"
        return value, None
    if param.kind == "date":
        try:
            return date.fromisoformat(value), None
        except ValueError:
            return None, f"{param.name} must be a date like 2026-12-07"
    raise ValueError(f"unhandled kind {param.kind}")  # pragma: no cover - kinds are closed above


def parse(text: str) -> Parsed:
    """Parse and validate one command line. Never raises for user input."""
    try:
        tokens = shlex.split(text)
    except ValueError as error:
        return Parsed(None, errors=[f"could not read the command: {error}"])
    if not tokens or not tokens[0].startswith("/"):
        return Parsed(None, errors=["a command starts with / followed by its name, e.g. /social-post"])
    name = tokens[0][1:].split("@", 1)[0]
    command = BY_NAME.get(name)
    if command is None:
        close = sorted(BY_NAME)
        return Parsed(None, errors=[f"unknown command /{name}. Valid commands: " + ", ".join(f"/{n}" for n in close)])

    valid = {p.name: p for p in _all_params(command)}
    result = Parsed(command)
    seen: set[str] = set()
    for token in tokens[1:]:
        if "=" not in token:
            result.errors.append(f"'{token}' is not key=value. Positional values are not supported yet")
            continue
        key, raw = token.split("=", 1)
        if key not in valid:
            result.errors.append(f"unknown key '{key}'. Valid keys: {', '.join(valid)}")
            continue
        if key in seen:
            result.errors.append(f"'{key}' is given more than once")
            continue
        seen.add(key)
        value, problem = _check_one(valid[key], raw)
        if problem:
            result.errors.append(problem)
        else:
            result.values[key] = value
            if valid[key].needs_brand_profile:
                result.unchecked.append(key)

    for param in valid.values():
        if param.name not in result.values and param.default is not None:
            default, _ = _check_one(param, str(param.default))
            result.values[param.name] = default
    for param in valid.values():
        if param.required and param.name not in result.values and param.name not in result.missing:
            result.missing.append(param.name)
    if command.one_of and not any(name_ in result.values for name_ in command.one_of):
        result.missing.append(" or ".join(command.one_of))
    return result


def next_question(parsed: Parsed) -> dict[str, Any] | None:
    """The next missing parameter to ask for, one at a time, with its allowed values as buttons."""
    if not parsed.missing:
        return None
    first = parsed.missing[0]
    if " or " in first:
        return {"param": first, "choices": []}
    param = next(p for p in _all_params(parsed.command) if p.name == first)
    return {"param": first, "choices": list(param.choices)}


def help_text(name: str | None = None) -> str:
    """Generated from the same specs that validate, so it cannot drift."""
    if name is None:
        return "\n".join(f"/{c.name} - {c.summary}" for c in COMMANDS)
    command = BY_NAME.get(name.lstrip("/"))
    if command is None:
        return f"unknown command /{name.lstrip('/')}"
    lines = [f"/{command.name} - {command.summary} (risk {command.risk})"]
    for param in _all_params(command):
        bits = [param.kind]
        if param.required:
            bits.append("required")
        if param.default is not None:
            bits.append(f"default {param.default}")
        if param.choices:
            bits.append("one of " + "|".join(param.choices))
        lines.append(f"  {param.name}: " + ", ".join(bits))
    if command.one_of:
        lines.append("  give at least one of: " + " or ".join(command.one_of))
    return "\n".join(lines)


def bind_commands(conn: sqlite3.Connection, *, now: datetime | None = None) -> dict[str, str]:
    """Ensure each command has a binding row. Returns command -> status. Idempotent."""
    stamp = iso(now or utc_now())
    result: dict[str, str] = {}
    with transaction(conn):
        for command in COMMANDS:
            row = conn.execute("SELECT status FROM command_bindings WHERE command = ?", (command.name,)).fetchone()
            if row is not None:
                result[command.name] = row["status"]
                continue
            if command.new_discipline is not None:
                key = f"command|{command.name}"
                task_id = ids.lookup(conn, key)
                if task_id is None:
                    code = ids.DISCIPLINE_CODES[command.new_discipline]
                    task_id = ids.allocate_number(code, ids.registry_ids(conn))
                    ids.record(conn, key, task_id, now)
                status = "provisional"
            else:
                task_id, status = None, "pending_task_library"
            conn.execute(
                "INSERT INTO command_bindings (command, task_id, status, updated_at) VALUES (?, ?, ?, ?)",
                (command.name, task_id, status, stamp),
            )
            result[command.name] = status
    return result


def bind(
    conn: sqlite3.Connection,
    command: str,
    task_id: str,
    *,
    actor: str,
    now: datetime | None = None,
) -> None:
    """Bind a command to a library task. Owner only, and only once the template is loaded and active."""
    if not actor.startswith("user:"):
        raise state.TransitionError("not_a_human", "only the owner can bind a command to a task")
    if command not in BY_NAME:
        raise state.TransitionError("unknown_command", f"/{command} is not a command")
    with transaction(conn):
        template = conn.execute("SELECT status FROM task_templates WHERE task_id = ?", (task_id,)).fetchone()
        if template is None:
            raise state.TransitionError("unknown_template", f"task {task_id} is not in the loaded library")
        if template["status"] != "active":
            raise state.TransitionError("template_not_active", f"task {task_id} is {template['status']}")
        cursor = conn.execute(
            "UPDATE command_bindings SET task_id = ?, status = 'bound', updated_at = ? WHERE command = ?",
            (task_id, iso(now or utc_now()), command),
        )
        if cursor.rowcount != 1:
            raise state.TransitionError("binding_missing", f"run bind_commands before binding /{command}")
        audit(
            conn,
            actor=actor,
            surface="api",
            action="command.bind",
            subject=f"command:{command}",
            outcome="bound",
            payload={"task_id": task_id},
            now=now,
        )


def invoke(
    conn: sqlite3.Connection,
    text: str,
    *,
    update_id: str,
    actor: str,
    surface: str = "telegram_bot",
    now: datetime | None = None,
) -> dict[str, Any]:
    """Run one command line. Returns a status dict. Creates a task only when bound."""
    if not update_id:
        raise ValueError("update_id is required (Telegram update_id or web request id)")
    parsed = parse(text)
    base = {"command": parsed.command.name if parsed.command else None}
    if parsed.errors:
        return {**base, "status": "invalid", "errors": parsed.errors}
    if parsed.missing:
        return {**base, "status": "needs_parameter", "question": next_question(parsed)}

    brand = parsed.values.get("brand")  # None only for brand-optional commands (general guidance)
    if brand is not None and not isinstance(brand, int):
        return {**base, "status": "brand_unresolved",
                "message": "brand slugs need the brand registry, which is not built; pass the numeric brand ID"}

    command = parsed.command
    bind_row = conn.execute(
        "SELECT task_id, status FROM command_bindings WHERE command = ?", (command.name,)
    ).fetchone()
    if bind_row is None:
        bind_commands(conn, now=now)
        bind_row = conn.execute(
            "SELECT task_id, status FROM command_bindings WHERE command = ?", (command.name,)
        ).fetchone()
    if bind_row["status"] != "bound":
        reason = {
            "pending_task_library": "its task is in the owner's 138-task file, which is not loaded",
            "provisional": "its task ID is provisional and awaits owner confirmation and a loaded template",
        }[bind_row["status"]]
        return {**base, "status": "not_bound", "message": f"/{command.name} cannot run: {reason}",
                "binding": bind_row["status"]}

    params = {key: value for key, value in parsed.values.items() if key != "brand"}
    task_id, created = state.create_task(
        conn,
        template_id=bind_row["task_id"],
        brand_id=brand,
        title=f"/{command.name} for brand {brand}",
        idempotency_key=f"command:{surface}:{update_id}",
        actor=actor,
        command=command.name,
        params=params,
        now=now,
    )
    audit(
        conn,
        actor=actor,
        surface=surface,
        action="command.invoke",
        subject=f"task:{task_id}",
        outcome="created" if created else "duplicate",
        payload={"command": command.name, "update_id": update_id, "unchecked": parsed.unchecked},
        now=now,
    )
    return {**base, "status": "created" if created else "duplicate", "task_id": task_id,
            "unchecked": parsed.unchecked}
