# ruff: noqa: F811 - the panel/store fixtures are imported from test_v050
"""0.16.2: the sidebar's sections open and close, with their pages (the tabs) under them."""

from __future__ import annotations

import re

from test_v050 import make_request, panel, store  # noqa: F401


def nav(html: str) -> str:
    return re.search(r'<nav class="sidenav".*?</nav>', html, re.S).group(0)


def group(html: str, key: str) -> tuple[bool, list[str]]:
    """(is it open, the links under it) for one sidebar group."""
    n = nav(html)
    arrow = rf'<button type="button" class="navtoggle" data-group="{key}" aria-expanded="(true|false)"'
    toggle = re.search(arrow, n)
    pages = re.search(rf'<div class="navsub" id="nav-{key}"( hidden)?>(.*?)</div>\s*</div>', n, re.S)
    assert toggle and pages, key
    open_ = toggle.group(1) == "true"
    assert open_ == (pages.group(1) is None), f"{key}: arrow and pages disagree"
    return open_, re.findall(r'<a class="sub" href="([^"]+)"', pages.group(2))


def current(html: str) -> dict[str, str]:
    return dict(re.findall(r'<a class="sub" href="([^"]+)" aria-current="(page|true)"', nav(html)))


def test_each_section_lists_its_pages(panel):
    _, c = panel
    html = c.get("/").text
    assert group(html, "calendars")[1] == ["/calendars", "/my-calendars", "/school"]
    assert group(html, "meetings")[1] == ["/requests", "/video-calls"]
    assert group(html, "settings")[1] == ["/settings", "/notifications", "/setup"]
    sharing = group(html, "sharing")[1]
    assert sharing[0] == "/sharing" and sharing[-3:] == ["/people", "/rules", "/preview"]
    assert "/audiences/coworkers" in sharing  # the audiences sit under Audiences
    assert 'data-group="overview"' not in nav(html)  # nothing to open
    assert 'href="/" aria-current="page">Overview' in nav(html)


def test_only_the_current_section_is_open_at_first(panel):
    _, c = panel
    html = c.get("/school").text
    assert group(html, "calendars")[0] is True
    assert not any(group(html, k)[0] for k in ("sharing", "meetings", "settings"))
    assert current(html) == {"/school": "page"}
    assert 'href="/calendars" aria-current="true">Calendars' in nav(html)
    assert not any(group(c.get("/").text, k)[0] for k in ("calendars", "sharing", "meetings", "settings"))


def test_detail_pages_mark_their_parent(panel):
    _, c = panel
    html = c.get("/audiences/coworkers").text
    assert group(html, "sharing")[0] is True
    assert current(html) == {"/audiences/coworkers": "page"}  # not Audiences as well
    assert current(c.get("/calendars/lab").text) == {"/calendars": "true"}


def test_the_browser_choice_is_kept(panel):
    _, c = panel
    c.cookies.set("kalends_nav", "sharing:1|calendars:0")
    html = c.get("/calendars").text
    assert group(html, "calendars")[0] is False  # closed by choice, even on its own page
    assert group(html, "sharing")[0] is True
    assert group(html, "meetings")[0] is False
    c.cookies.set("kalends_nav", "sharing:yes|overview:1|bogus:1|" + "x" * 300)
    html = c.get("/calendars").text
    assert group(html, "calendars")[0] is True and group(html, "sharing")[0] is False


def test_waiting_requests_show_on_the_section_and_the_page(panel):
    rt, c = panel
    make_request(rt)
    n = nav(c.get("/").text)
    assert re.search(r'>Meetings <span class="count">1</span></a>', n)
    assert re.search(r'href="/requests"[^>]*>Requests <span class="count">1</span></a>', n)


def test_arrow_script_and_styles_are_served(panel):
    _, c = panel
    assert "kalends_nav=" in c.get("/static/admin.js").text
    assert ".navtoggle" in c.get("/static/admin.css").text
