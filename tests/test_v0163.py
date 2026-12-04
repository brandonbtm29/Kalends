# ruff: noqa: F811 - the panel/store fixtures are imported from test_v050
"""0.16.3: the School dates calendar, safer file saves next to Syncthing, clearer mail-server errors."""

from __future__ import annotations

import smtplib
from datetime import UTC, date, datetime
from pathlib import Path

import pytest
from markupsafe import escape
from test_v0140 import FALL, ROWS, Site, page, school_on
from test_v050 import csrf_rev, panel, store  # noqa: F401

from kalends import fileops
from kalends.notify import _safe_error
from kalends.school import careers_of, date_choices, date_key, read_calendar, school_dates_ics

DROP = 'Last day to drop 15 week session classes without "WD"'
GRAD = "Graduation application deadline"


# -- saving files while Syncthing has them open ---------------------------------------------------


def test_replace_tries_again_on_windows_while_the_file_is_busy(tmp_path, monkeypatch):
    src, dst = tmp_path / "new.tmp", tmp_path / "state.json"
    src.write_text("new")
    dst.write_text("old")
    real, calls = fileops.os.replace, []

    def busy_twice(a, b):
        calls.append(1)
        if len(calls) <= 2:
            raise PermissionError(5, "Access is denied")
        real(a, b)

    monkeypatch.setattr(fileops.os, "replace", busy_twice)
    monkeypatch.setattr(fileops.time, "sleep", lambda s: None)
    monkeypatch.setattr(fileops.sys, "platform", "win32")
    fileops.replace(src, dst)
    assert dst.read_text() == "new" and len(calls) == 3


def test_replace_gives_up_and_other_systems_dont_wait(tmp_path, monkeypatch):
    def always(a, b):
        raise PermissionError(5, "Access is denied")

    monkeypatch.setattr(fileops.os, "replace", always)
    waits = []
    monkeypatch.setattr(fileops.time, "sleep", waits.append)
    monkeypatch.setattr(fileops.sys, "platform", "win32")
    with pytest.raises(PermissionError):
        fileops.replace(tmp_path / "a", tmp_path / "b")
    assert waits == list(fileops.WAITS)
    waits.clear()
    monkeypatch.setattr(fileops.sys, "platform", "linux")  # a real permission problem: say so at once
    with pytest.raises(PermissionError):
        fileops.replace(tmp_path / "a", tmp_path / "b")
    assert waits == []


# -- mail-server errors that say what to change ---------------------------------------------------


def test_an_imap_port_is_named_and_bridge_passwords_explained():
    imap = smtplib.SMTPConnectError(-1, b"[CAPABILITY AUTH=PLAIN IDLE IMAP4rev1 STARTTLS] Proton Mail Bridge")
    assert "IMAP" in _safe_error(imap) and "1025" in _safe_error(imap)
    refused = smtplib.SMTPAuthenticationError(454, b"4.7.0 unknown error")
    assert "Bridge on this computer" in _safe_error(refused) and "Proton password" in _safe_error(refused)


def test_the_email_form_says_which_bridge(panel):
    _, c = panel
    html = c.get("/notifications").text
    assert "<strong>on this computer</strong>" in html and "not the IMAP ones" in html


# -- picking dates --------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "text, expected",
    [
        ("G/U", {"G", "U"}),
        ("G", {"G"}),
        ("U", {"U"}),
        ("Graduate", {"G"}),
        ("Undergraduate", {"U"}),
        ("Grad / Undergrad", {"G", "U"}),
        (None, set()),
        ("", set()),
    ],
)
def test_careers(text, expected):
    assert careers_of(text) == expected


ROWS_PLUS = ROWS + [
    (
        "Fall",
        "Last day to add 1st 5 week session classes without signatures",
        "G/U",
        "Aug 25, 2026",
        "Aug 24, 2027",
    ),
]


@pytest.fixture
def reading(store):
    return read_calendar(page(ROWS_PLUS), store.current(), date(2026, 12, 3))


def test_choices_are_grouped_one_per_name(reading):
    ch = {c.title: c for c in date_choices(reading)}
    assert ch[DROP].kind == "deadlines" and not ch[DROP].short and len(ch[DROP].spans) == 2  # two years
    assert ch["Last day to add 1st 5 week session classes without signatures"].short
    assert ch["Last day to withdraw from intersession classes"].short
    assert ch[GRAD].kind == "deadlines" and ch[GRAD].careers == {"G", "U"}
    assert ch["Commencement"].kind == "other" and ch["Final grades due"].kind == "deadlines"
    assert ch["Start of term"].kind == "terms" and ch["Labor Day holiday - University closed"].kind == "terms"
    assert "Registration begins" not in ch  # no date on the page
    nxt = ch[DROP].next_span(date(2026, 12, 3))
    assert nxt == (date(2027, 9, 5), date(2027, 9, 5))
    # short sessions come after the main ones
    order = [c.short for c in date_choices(reading)]
    assert order == sorted(order)


def test_choices_follow_the_career_boxes(reading):
    grad = {c.title: c for c in date_choices(reading, ["G"])}
    assert len(grad[GRAD].spans) == 2  # the G/U Nov 1 rows; the U-only Oct 1 rows are left out
    assert all(s[0].month == 11 for s in grad[GRAD].spans)
    assert date_choices(reading, []) == []  # every row here names a career


def test_ignored_rows_are_not_offered(store):
    def ignore(d):
        d.section("school")["ignore"] = ["Fall | Commencement | G/U"]

    store.update(ignore)
    r = read_calendar(
        page(ROWS_PLUS), store.current(), date(2026, 12, 3), ignore=store.current().school.ignore
    )
    assert "Commencement" not in {c.title for c in date_choices(r)}


def test_the_calendar_has_the_picked_dates_all_day(store, reading):
    def pick(d):
        d.section("school").update(
            {
                "name": "Example University",
                "dates": {"picked": [DROP, GRAD, "Commencement"], "careers": ["G"]},
            }
        )

    cfg = store.update(pick)
    raw = school_dates_ics(reading, cfg)
    assert raw == school_dates_ics(reading, cfg)  # the same picks give the same file
    text = raw.replace("\r\n ", "")  # unfold long lines
    assert text.count("BEGIN:VEVENT") == 6  # drop x2, graduation (G/U) x2, commencement x2
    assert "DTSTART;VALUE=DATE:20260906" in text and "DTEND;VALUE=DATE:20260907" in text
    assert "DTSTART;VALUE=DATE:20261211" in text and "DTEND;VALUE=DATE:20261213" in text  # two days
    assert "20261001" not in text  # the undergraduate deadline
    assert "Fall 2026 · G/U · From Example University's academic calendar" in text
    assert "TRANSP:TRANSPARENT" in text and "X-WR-CALNAME:School dates" in text


# -- on the School page ---------------------------------------------------------------------------


def test_school_dates_from_the_panel(panel):
    rt, c = panel
    rt.apply(rt.store.update(school_on), fetch=False)
    rt.check_school(Site(page(ROWS_PLUS)).client(), force=True)
    html = c.get("/school").text
    assert 'id="dates"' in html and "Whose dates" in html and "Deadlines" in html and "Term dates" in html
    assert f'value="{escape(date_key(DROP))}"' in html and "shorter session" in html
    csrf, _ = csrf_rev(c, "/school")
    shown = [date_key(x[1]) for x in ROWS_PLUS if "TBD" not in x[3] and "Mid" not in x[3]]
    r = c.post(
        "/school/dates",
        data={
            "csrf": csrf,
            "calendar": "on",
            "has_careers": "1",
            "career_G": "on",
            "career_U": "on",
            "shown": shown,
            "pick": [date_key(DROP), date_key(GRAD), "made up"],
        },
    )
    assert r.headers["location"] == "/school?ok=saved#dates"
    cfg = rt.cfg
    assert cfg.school.dates.picked == [date_key(DROP), date_key(GRAD)] and cfg.school.dates.careers == [
        "G",
        "U",
    ]
    cid = next(cid for cid, cal in cfg.calendars.items() if cal.school)
    assert cfg.calendars[cid].name == "School dates" and not cfg.calendars[cid].local
    assert all(cfg.level_for(a, cid).value == "hidden" for a in cfg.audiences.values())  # nobody sees it yet
    path = Path(cfg.calendars[cid].url)
    assert path.is_file() and path.read_text(encoding="utf-8").count("BEGIN:VEVENT") == 6
    start = datetime(2026, 9, 1, tzinfo=UTC)
    titles = {
        e.summary
        for e in rt.kalends.events_between(start, datetime(2026, 12, 1, tzinfo=UTC))
        if e.calendar_id == cid
    }
    assert titles == {DROP, GRAD}
    assert rt.kalends.update_school_dates() is False  # nothing new: the file is left alone

    # on the Calendars pages it points back here, and its link can't be replaced
    assert 'href="/school#dates">From the School page' in c.get("/calendars").text
    edit = c.get(f"/calendars/{cid}").text
    assert "Pick its dates on the School page" in edit and 'name="url"' not in edit

    # graduate only: the undergraduate deadline goes, a pick the boxes hide stays picked
    csrf, _ = csrf_rev(c, "/school")
    c.post(
        "/school/dates",
        data={"csrf": csrf, "calendar": "on", "has_careers": "1", "career_G": "on", "shown": shown,
              "pick": [date_key(DROP), date_key(GRAD)]},
    )  # fmt: skip
    assert rt.cfg.school.dates.careers == ["G"]
    assert path.read_text(encoding="utf-8").count("BEGIN:VEVENT") == 4
    html = c.get("/school").text
    assert 'name="career_U" ' in html and 'name="career_U" checked' not in html

    # turning it off removes the calendar (the picks are kept for next time)
    csrf, _ = csrf_rev(c, "/school")
    c.post("/school/dates", data={"csrf": csrf, "has_careers": "1", "career_G": "on", "shown": []})
    assert not any(cal.school for cal in rt.cfg.calendars.values()) and not path.exists()
    assert rt.cfg.school.dates.picked == [date_key(DROP), date_key(GRAD)]
    assert all(cid not in a.calendars for a in rt.cfg.audiences.values())


def test_fall_rows_still_shape_the_terms(store):
    """Picking dates doesn't change what school mode does with the same rows."""
    r = read_calendar(page(FALL), store.current(), date(2026, 12, 3))
    assert {t.name for t in r.terms} == {"Fall 2026", "Fall 2027"}
