# ruff: noqa: F811 - the panel/store fixtures are imported from test_v050
"""0.17.0: a calendars list on your own page, to tick calendars on and off."""

from __future__ import annotations

import re
from html import unescape

from conftest import WEEK
from fastapi.testclient import TestClient
from test_v050 import csrf_rev, panel, store  # noqa: F401

from kalends.web import calbar
from kalends.web.app import create_app
from kalends.web.auth import feed_token

W = WEEK.isoformat()
PW = "my own long password"


def own_page(rt, c, mutate=None):
    """Turn on My calendar with a password; return (audience id, slug, signed-in public client)."""

    def setup(d):
        d.ensure_self()
        if mutate:
            mutate(d)

    cfg = rt.store.update(setup)
    rt.apply(cfg, fetch=False)
    rt.refresh()
    aid, _ = rt.cfg.self_audience
    csrf, _ = csrf_rev(c, f"/audiences/{aid}")
    c.post(
        f"/audiences/{aid}/password", data={"csrf": csrf, "action": "set", "password": PW, "password2": PW}
    )
    slug = rt.cfg.audiences[aid].slug
    pub = client(rt)
    pub.post(f"/a/{slug}/login", data={"password": PW, "next": f"/a/{slug}/week/{W}"})
    return aid, slug, pub


def client(rt) -> TestClient:
    return TestClient(
        create_app(rt.cfg, kalends=rt.kalends, background_refresh=False), follow_redirects=False
    )


def bar(html: str) -> str:
    m = re.search(r'<aside class="calbar".*?</aside>', html, re.S)
    return m.group(0) if m else ""


def boxes(html: str) -> dict[str, bool]:
    """Calendar name -> ticked, as the list shows them."""
    out = {}
    for m in re.finditer(r'<label class="cal[^"]*"[^>]*title="([^"]+)">\s*<input ([^>]*)>', bar(html)):
        out[unescape(m.group(1))] = "checked" in m.group(2)
    return out


def untick(pub, slug, rt, *names, view="week"):
    keep = [calbar.key_of(cid) for cid, cal in rt.cfg.calendars.items() if cal.name not in names]
    r = pub.get(f"/a/{slug}/{view}/{W}", params=[("cals", "1"), *[("show", k) for k in keep]])
    assert r.status_code == 303 and r.headers["location"] == f"/a/{slug}/{view}/{W}"
    return r


def test_grouping_by_account_and_cookie_round_trip(panel):
    rt, _ = panel
    cfg = rt.cfg
    assert calbar.section_of(cfg, "lab", "iCloud | Classes and TA") == ("iCloud", "Classes and TA")
    assert calbar.section_of(cfg, "lab", "Lab") == ("Calendars", "Lab")
    assert calbar.section_of(cfg, "lab", " | odd") == ("Calendars", " | odd")
    aud = cfg.audiences["partner"]
    assert calbar.hidden_ids(cfg, aud, calbar.key_of("lab")) == frozenset()  # only your own page


def test_own_page_lists_calendars_and_hides_unticked_ones(panel):
    rt, c = panel

    def names(d):
        d.calendars["personal"]["name"] = "iCloud | Personal"
        d.calendars["family"]["name"] = "iCloud | Family"
        d.calendars["lab"]["name"] = "Outlook | Lab"

    aid, slug, pub = own_page(rt, c, names)
    html = pub.get(f"/a/{slug}/week/{W}").text
    side = bar(html)
    assert re.findall(r"<legend>([^<]+)</legend>", side) == ["iCloud", "Outlook", "Calendars"]
    assert boxes(html) == {
        "iCloud | Personal": True,
        "Outlook | Lab": True,
        "Classes": True,
        "iCloud | Family": True,
    }
    assert '<ul class="legend">' not in html  # the list replaces the colour key here
    assert "Group meeting (moved)" in html and "Grandma visit" in html

    r = untick(pub, slug, rt, "Outlook | Lab", "iCloud | Family")
    cookie = r.headers["set-cookie"]
    assert f"Path=/a/{slug}" in cookie and "HttpOnly" in cookie and "SameSite=lax" in cookie
    assert "lab" not in cookie.split(";")[0] and "family" not in cookie.split(";")[0]  # keys, not ids
    html = pub.get(f"/a/{slug}/week/{W}").text
    assert "Group meeting (moved)" not in html and "Grandma visit" not in html
    assert "Dinner with Sam" in html
    assert boxes(html)["Outlook | Lab"] is False and boxes(html)["iCloud | Personal"] is True
    assert "2 of 4 hidden" in bar(html) and "?cals=all" in bar(html)

    # every view follows the list; the agenda (phone) too, and the day view
    for view, day in (("month", "2026-10-01"), ("day", "2026-10-27"), ("year", "2026-01-01")):
        page = pub.get(f"/a/{slug}/{view}/{day}").text
        assert '<aside class="calbar"' in page
        if view != "year":
            assert "Grandma visit" not in page

    # nothing else changes: the subscription feed, your settings, other people's pages
    feed = pub.get(f"/a/{slug}/feed/{feed_token(rt.cfg, aid)}.ics").text
    assert "Group meeting" in feed and "Grandma visit" in feed
    assert "hidden" not in {lv.value for lv in rt.cfg.audiences[aid].calendars.values()}

    # Show all forgets the choice
    r = pub.get(f"/a/{slug}/week/{W}?cals=all")
    assert r.status_code == 303 and 'kalends_hide=""' in r.headers["set-cookie"]
    pub.cookies.delete("kalends_hide")
    assert "Grandma visit" in pub.get(f"/a/{slug}/week/{W}").text


def test_shared_pages_never_get_the_list(panel):
    rt, c = panel
    _, slug, pub = own_page(rt, c)
    partner = rt.cfg.audiences["partner"]
    other = client(rt)
    other.post(f"/a/{partner.slug}/login", data={"password": "correct horse battery"})
    other.cookies.set("kalends_hide", calbar.key_of("family"), path=f"/a/{partner.slug}")
    r = other.get(f"/a/{partner.slug}/week/{W}?cals=1")
    assert r.status_code == 200 and "set-cookie" not in r.headers  # the query does nothing there
    assert '<aside class="calbar"' not in r.text and "Grandma visit" in r.text
    assert '<ul class="legend">' in r.text


def test_list_needs_signing_in(panel):
    rt, c = panel
    _, slug, _ = own_page(rt, c)
    anon = client(rt)
    r = anon.get(f"/a/{slug}/week/{W}?cals=1")
    assert r.status_code == 303 and "/login" in r.headers["location"] and "set-cookie" not in r.headers


def test_a_merged_event_stays_when_a_copy_is_on_a_ticked_calendar(panel):
    rt, c = panel

    def copy(d):
        d.calendars["labcopy"] = {"name": "Lab copy", "url": d.calendars["lab"]["url"]}

    _, slug, pub = own_page(rt, c, copy)
    assert rt.cfg.overrides.merge_duplicates
    untick(pub, slug, rt, "Lab")
    html = pub.get(f"/a/{slug}/week/{W}").text
    assert "Group meeting (moved)" in html  # still on Lab copy
    untick(pub, slug, rt, "Lab", "Lab copy")
    assert "Group meeting (moved)" not in pub.get(f"/a/{slug}/week/{W}").text


def test_tampered_or_stale_cookie_is_ignored(panel):
    rt, c = panel
    _, slug, pub = own_page(rt, c)
    pub.cookies.set("kalends_hide", "not-a-key." + "x" * 5000, path=f"/a/{slug}")
    html = pub.get(f"/a/{slug}/week/{W}").text
    assert all(boxes(html).values()) and "hidden</span>" not in bar(html)


def test_school_dates_show_on_your_own_page_only(store):
    store.update(lambda d: d.ensure_self())
    cid = []
    store.update(lambda d: cid.append(d.add_school_calendar()))
    cfg = store.current()
    me = cfg.audiences["me"]
    assert cfg.level_for(me, cid[0]).value == "full"
    assert all(cfg.level_for(a, cid[0]).value == "hidden" for aid, a in cfg.audiences.items() if aid != "me")
    assert calbar.section_of(cfg, cid[0], "School dates") == ("Kalends", "School dates")


# The settings panel limited to your Tailscale account still opens on the Kalends computer itself.


def locked(rt, *users):
    rt.store.update(lambda d: d.section("admin").__setitem__("allowed_tailscale_users", list(users)))
    rt.apply(rt.store.current(), fetch=False)


def visitor(rt, client=("127.0.0.1", 50123), base="http://127.0.0.1:8001"):
    from kalends.web.admin import create_admin_app

    return TestClient(create_admin_app(rt), base_url=base, client=client, follow_redirects=False)


def test_shortcut_still_opens_a_locked_panel(panel):
    rt, _ = panel
    locked(rt, "me@example.com")
    assert visitor(rt).get("/login").status_code == 200  # the shortcut: http://127.0.0.1:8001
    assert visitor(rt, base="http://localhost:8001").get("/login").status_code == 200
    assert visitor(rt, ("::1", 50123), "http://[::1]:8001").get("/login").status_code == 200
    # through `tailscale serve`: a listed login gets in, nobody else does
    serve = {"X-Forwarded-For": "100.64.0.9", "X-Forwarded-Proto": "https"}
    assert (
        visitor(rt).get("/login", headers={**serve, "Tailscale-User-Login": "Me@Example.com"}).status_code
        == 200
    )
    assert (
        visitor(rt).get("/login", headers={**serve, "Tailscale-User-Login": "other@example.com"}).status_code
        == 403
    )
    assert visitor(rt).get("/login", headers=serve).status_code == 403  # a tagged device: no login


def test_lock_cannot_be_dodged_by_looking_local(panel):
    rt, _ = panel
    locked(rt, "me@example.com")
    # Serve keeps whatever Host a visitor sends, but always sets these
    for h in (
        {"X-Forwarded-For": "100.64.0.9"},
        {"X-Forwarded-Proto": "https"},
        {"X-Forwarded-Host": "x"},
        {"Tailscale-User-Login": "other@example.com"},
        {"Tailscale-Headers-Info": "x"},
    ):
        assert visitor(rt).get("/login", headers=h).status_code == 403, h
    assert visitor(rt, base="https://btm-nova.example.ts.net:8443").get("/login").status_code == 403
    assert visitor(rt, ("100.64.0.9", 50123)).get("/login").status_code == 403  # not this computer
    assert visitor(rt, ("testclient", 50123)).get("/login").status_code == 403


def test_settings_say_which_account_you_use(panel):
    rt, c = panel
    html = c.get("/settings", headers={"Tailscale-User-Login": "me@example.com"}).text
    assert "You're using <strong>me@example.com</strong> now." in html
    v = visitor(rt)
    from test_v050 import ADMIN_PW

    v.post("/login", data={"password": ADMIN_PW})
    assert "You opened this page on this computer directly" in v.get("/settings").text
