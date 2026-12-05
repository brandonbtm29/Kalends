"""The calendar list beside your own page ("My calendar"): tick calendars on and off.

Only your own view gets it. What you untick is kept in a cookie in that browser and only changes
what that page shows: not your settings, your subscription feed, downloads or anyone else's page.
Calendars are grouped by the account part of their names ("iCloud | Personal" goes under iCloud),
the way Apple Calendar groups them by account.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field

from ..config import AppConfig, AudienceCfg
from ..render.week import PALETTE_SIZE, SHOWN_LEVELS

COOKIE = "kalends_hide"
MAX_KEYS = 200  # more than anyone has calendars; keeps a tampered cookie cheap to read
SEP = " | "


def key_of(calendar_id: str) -> str:
    """A short stand-in for a calendar id in the cookie and the form (ids can hold any character)."""
    return hashlib.sha256(calendar_id.encode()).hexdigest()[:10]


def listed(cfg: AppConfig, audience: AudienceCfg) -> list[str]:
    """Calendars on this page, in settings order (ones left out of it aren't listed)."""
    return [cid for cid in cfg.calendars if cfg.level_for(audience, cid) in SHOWN_LEVELS]


def hidden_ids(cfg: AppConfig, audience: AudienceCfg, cookie: str | None) -> frozenset[str]:
    """The calendars this browser unticked. Unknown or stale keys are ignored."""
    if not audience.self_view or not cookie:
        return frozenset()
    wanted = set(cookie.split(".")[:MAX_KEYS])
    return frozenset(cid for cid in listed(cfg, audience) if key_of(cid) in wanted)


def cookie_value(cfg: AppConfig, audience: AudienceCfg, shown_keys: list[str] | None) -> str:
    """What to remember after the form is sent; ``None`` (Show all) or nothing unticked gives ""."""
    if shown_keys is None:
        return ""
    shown = set(shown_keys)
    return ".".join(key_of(cid) for cid in listed(cfg, audience) if key_of(cid) not in shown)


@dataclass
class CalItem:
    key: str
    label: str  # the name without its account part
    title: str  # the full name
    color_class: str
    color: str | None
    marker: str
    shown: bool


@dataclass
class Section:
    name: str
    items: list[CalItem] = field(default_factory=list)


@dataclass
class CalBar:
    sections: list[Section]
    hidden: int
    total: int


def section_of(cfg: AppConfig, calendar_id: str, name: str) -> tuple[str, str]:
    """("iCloud", "Personal") for "iCloud | Personal"; Kalends' own calendars go under Kalends."""
    account, sep, rest = name.partition(SEP)
    if sep and account.strip() and rest.strip():
        return account.strip(), rest.strip()
    cal = cfg.calendars[calendar_id]
    return ("Kalends" if cal.local or cal.school else "Calendars"), name


def build(cfg: AppConfig, audience: AudienceCfg, hidden: frozenset[str]) -> CalBar:
    order = list(cfg.calendars)
    sections: dict[str, Section] = {}
    for cid in listed(cfg, audience):
        d = cfg.display_for(audience, cid)
        name, label = section_of(cfg, cid, d.name)
        idx = order.index(d.palette_id) % PALETTE_SIZE
        sections.setdefault(name, Section(name)).items.append(
            CalItem(key_of(cid), label, d.name, f"c{idx}", d.color, d.glyph, cid not in hidden)
        )
    total = sum(len(s.items) for s in sections.values())
    return CalBar(list(sections.values()), len(hidden), total)
