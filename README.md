# Kalends

[![CI](https://github.com/brandonbtm29/Kalends/actions/workflows/ci.yml/badge.svg)](https://github.com/brandonbtm29/Kalends/actions/workflows/ci.yml)
[![Latest release](https://img.shields.io/github/v/release/brandonbtm29/Kalends)](https://github.com/brandonbtm29/Kalends/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**Share your schedule without sharing your calendar.**

*Kalends* (KAL-endz) were the first day of each month in the Roman calendar, and the word "calendar" comes from it. The project was called **Glimpse** until version 0.11; existing installs update in place and keep their links, subscriptions and settings.

Kalends merges your Google, Outlook/Microsoft 365 and iCloud calendars into one weekly view, then lets you decide, person by person and calendar by calendar, how much each viewer sees. Your partner can see everything; coworkers can see "Busy" blocks during work hours; a calendar can be hidden from someone entirely. Each audience gets its own link, with an optional password.

It runs on your own computer. Raw calendar data never leaves it; only already-filtered pages do.

![What a partner sees: full details across all calendars](docs/partner.png)

<table>
<tr>
<td width="62%"><img src="docs/coworkers.png" alt="What coworkers see: work hours only, busy blocks and labels"></td>
<td><img src="docs/phone-dark.png" alt="Phone view in dark mode"></td>
</tr>
<tr>
<td><sub>Coworkers: weekdays 8–6 only, work titles, classes shown as "Class", everything else "Busy"</sub></td>
<td><sub>Phones get a day-by-day list; dark mode follows the device</sub></td>
</tr>
</table>

## Features

- **Settings panel in your browser**: five sections (Calendars, Sharing, Meetings, Settings, plus an Overview) with tabs inside each. Add calendar links, decide who sees what, and preview every audience's exact view. Works from any device on your Tailscale network (Mac, Windows, phone); never exposed publicly.
- **Any number of calendars** from Google, Outlook / Microsoft 365, iCloud, or anything else that publishes an ICS feed.
- **Five detail levels**, set per audience *and* per calendar: `full`, `title`, `label`, `busy`, `hidden`.
- **Distinct colours and shapes**: every calendar gets its own colour out of 12, and can have a small shape or emoji (triangle, star, 🎓…) so its events stand out without relying on colour.
- **Calendar groups**: drag related calendars into a group (e.g. "Work" = university + lab) and set one level per group, with per-calendar exceptions. Some audiences can see just the group's name ("Work") instead of each calendar.
- **Time windows**: show an audience only certain days and hours (e.g. Mon–Fri 8:00–18:00).
- **Per-event overrides**: put `#private` in an event to make it "Busy" for everyone, or `#hide` to hide it. Events marked Private in Outlook/Google are treated as `#private` automatically.
- **Keyword privacy rules, on from the start**: suggested rules already turn health, job-search, and money/legal events (*doctor*, *therapy*, *interview*, *lawyer*…) into a plain Busy block for everyone. Add your own ("hide anything with *surprise*"), exempt an audience such as your partner, and preview which upcoming events a rule catches. Whole-word, case- and accent-insensitive.
- **Duplicate merging**: a meeting that's on two of your calendars (say, invited on work and copied to personal) shows once. If any copy is private or caught by a rule, that wins.
- **Optional passwords** per audience (Argon2-hashed, rate-limited, 30-day sign-in), and one-click "new link" to cut off access.
- **People with their own links**: put someone in an audience with a personal link. Move them between audiences, give the link an end date, see when they last looked, or cut off just them. Switch an audience's shared link off once everyone has their own.
- **Day, week, month, 3-month and year views**, chosen per audience. The longer views are heat maps of how busy each day is, never titles, plus multi-day trips at whatever level that audience may see.
- **Time zones**: viewers see your schedule in their own time (detected, or picked from a list), with your time a click away. Hour limits always stay on your clock.
- **Your own view**: an automatic *My calendar* page with every calendar in full (private events included), behind its own password, plus one phone subscription that merges all your calendars.
- **Kalends calendars**: make calendars right in Kalends (no other account needed), add one-off or repeating events in the panel, and share one as a subscription link for phones and calendar apps.
- **Meeting requests and booking**: an audience (say, coworkers) can ask for a meeting by picking one of your open times or suggesting one. You accept, decline or propose another time from the panel, or let open times be booked straight away. Confirmed meetings can land on a Kalends calendar automatically, and there's an optional public booking page. Open times come from *all* your calendars, so a hidden appointment still blocks the slot without revealing anything about it.
- **A new Zoom, Teams, Google Meet, Webex or Jitsi Meet meeting for every booking**: the person booking picks from the services you offer, each confirmed meeting gets its own link (shared only once it's confirmed), and cancelling deletes it. Or just use one fixed link.
- **Notifications on your phone, in your browser, by email or in Discord**: meeting requests, reminders before your events, a morning summary, calendars that stop updating, the first time someone opens a link, and changes on calendars other people edit. You pick which kind goes where.
- **Alerts for the people you share with**: an audience can let its viewers turn on alerts (browser notifications, email or the ntfy app) when plans change and before events start, showing only what that audience can see.
- **Website widget**: a small free/busy view of the next few days (no titles) for a lab, course or personal site, with an optional "Request a meeting" button. It has its own link and you choose which sites may embed it.
- **School mode**: tell Kalends your semesters (typed in, or read from your school's academic calendar: a calendar feed, or the web page with its table of dates). Viewers see "Fall 2026 · Week 7" and break days, class events pause over breaks and between terms, and Kalends tells you when the school changes its dates.
- **Excel download** of any visible week or month (works on phones too), and a **subscribe-able ICS feed** so viewers can add your (filtered) schedule to their own calendar app.
- Recurring events, moved/cancelled instances, all-day and overnight events, and daylight-saving changes all handled.
- **One double-click install** on Windows and macOS, then a guided setup in the browser. No administrator rights needed.
- Runs on Windows, macOS or Linux. One Python process, no database, no tracking.

<table>
<tr>
<td width="50%"><img src="docs/admin-sharing.png" alt="Settings panel: who sees what, calendar by audience"></td>
<td><img src="docs/admin-preview.png" alt="Settings panel: previewing exactly what coworkers see"></td>
</tr>
<tr>
<td><sub>Who sees what: one dropdown per calendar and audience</sub></td>
<td><sub>Preview: the exact page an audience gets, before you share it</sub></td>
</tr>
</table>

## How it fits together

```
                         ┌──────────────── your always-on PC ────────────────┐
Google  ─┐               │                                                   │
Outlook ─┼── ICS feeds ──►  Kalends  ── :8000 public pages ── Tailscale Funnel ──► anyone with a link
iCloud  ─┘               │           ── :8001 settings     ── Tailscale Serve  ──► only your devices
                         └───────────────────────────────────────────────────┘
```

- **Public pages** (port 8000) are what you share. Tailscale **Funnel** puts them on the internet at `https://<pc>.<tailnet>.ts.net`.
- **The settings panel** (port 8001) is only published with Tailscale **Serve**, which is reachable from devices signed in to *your* tailnet and nobody else, at `https://<pc>.<tailnet>.ts.net:8443`. It also needs its own admin password, and can be limited to specific Tailscale accounts (Settings → *Who can open this settings panel*). With that limit on, the Kalends shortcut on the Kalends computer itself still opens the panel, because it uses the panel's own address (`http://127.0.0.1:8001`) and not Tailscale; every visit through Tailscale needs a listed account.
- Both listen on `127.0.0.1` only, so nothing on your router is opened.

## How privacy works

- **Filtering happens on the server, before rendering.** If an audience may not see a title, the title is never put in the HTML, the Excel file, or the feed. There's nothing hidden "in the page" to dig out.
- **Busy blocks are anonymous**: no calendar name, no colour, no original event ID. Overlapping busy blocks are merged, so viewers can't count your meetings.
- **Overrides and privacy rules only reduce detail**, never increase it. When duplicates are merged, the strictest restriction on any copy applies.
- **Feed links stay on your PC** in `.env` (owner-only file permissions). The panel shows them masked; they're never logged, even in error messages, and the on-disk cache uses hashed file names.
- **Unguessable links**: each audience's address contains a random 128-bit slug. Pages send `noindex`, `no-store`, `no-referrer` and a strict Content-Security-Policy.

The test suite checks these rules directly, e.g. that no forbidden word appears anywhere in a coworker's HTML, Excel file or ICS feed, and that the panel never prints a feed link.

## Try the demo (2 minutes)

Requires Python 3.11+.

```bash
git clone https://github.com/brandonbtm29/Kalends.git
cd Kalends
python -m venv .venv
.venv/bin/pip install -e .            # Windows: .venv\Scripts\pip install -e .
.venv/bin/kalends -c examples/demo/config.yaml serve --no-admin
```

Then open:

- Coworker view (no password): <http://127.0.0.1:8000/a/demo-coworker-link-00>
- Partner view (password `demo-password`): <http://127.0.0.1:8000/a/demo-partner-link-000>

## Set it up

### 1. Install Tailscale (once)

[Download Tailscale](https://tailscale.com/download) and sign in on the computer that will host Kalends, and on the phone or laptop you'll manage it from, using the same account. The free Personal plan is enough.

### 2. Install Kalends

Get a copy into a permanent folder (e.g. your Documents folder). The best way is with [git](https://git-scm.com/downloads), because then Kalends can update itself from the settings panel:

```bash
git clone https://github.com/brandonbtm29/Kalends.git
```

(Or download the [latest release](https://github.com/brandonbtm29/Kalends/releases/latest) as a ZIP and unzip it. Everything works the same, except updates are done by hand.) Then:

| Host | Do this |
| --- | --- |
| **Windows** | Double-click **`Install Kalends.cmd`**. If Windows asks, choose *Run*. |
| **macOS** | Right-click **`Install Kalends.command`** → *Open* (only the first time; after that a double-click works). |
| **Linux** | Run `./scripts/unix/install.sh` |

The installer needs no administrator rights. It installs Python 3.12 for you if it's missing (Windows, with your OK), sets everything up in the folder, makes Kalends start automatically when you sign in, adds **Kalends settings** to the Start menu (Windows), asks whether you'd like a **Kalends shortcut** that opens the settings panel (on the desktop on Windows, in Applications on macOS, in the apps menu on Linux), and opens your browser. Running the installer again keeps an existing shortcut pointing at the right folder.

### 3. Finish in the browser

1. **Choose an admin password.** This first page only works on the computer running Kalends.
2. **Settings › This computer:** press **Turn on** for *Settings panel on your devices* and *Public share links*. The first time, Tailscale may ask you to approve HTTPS/Funnel; Kalends shows you the link, so approve it and press the button again. Kalends fills in your public address on its own.
3. **Calendars → Add a calendar**: paste each feed link (see below), press **Test link**, then **Add**.
4. **Who sees what → New audience**, then pick a level for each calendar. **Preview** shows exactly what each audience will see.
5. **Overview** lists every share link with a Copy button.

From then on, manage everything from any of your devices at `https://<host-name>.<tailnet>.ts.net:8443` (shown under Settings › This computer).

### Updating

Kalends checks GitHub once a day for a new [release](https://github.com/brandonbtm29/Kalends/releases) (you can turn this off in Settings) and shows a note in the settings panel when there is one. Your version is at the bottom of the panel's sidebar; the [changelog](CHANGELOG.md) lists what changed.

- **Installed with git:** open **Settings › This computer** and, under Updates, press **Update now**. Kalends backs up `config.yaml` and `.env` to `backups/`, switches to the new release, checks it can read your settings, and restarts. If the new version doesn't start, it goes back to the old one by itself. Details go to `logs/update.log`.
- **Installed from a ZIP:** unzip the new release over the same folder (your `config.yaml`, `.env` and calendar cache are never overwritten) and run the installer again.

Releases only ever move forward through tagged versions; unreleased work on `main` is never installed by the update button. If a release changes the format of `config.yaml`, Kalends upgrades your file automatically on start and keeps the original as `config.yaml.v<N>.bak`.

### Where your settings are kept

`config.yaml`, `.env` (secrets: calendar links, the server key, the admin password hash) and the files beside them (`state.json`, meeting requests, video sign-ins, alerts, school dates, Kalends calendars) live in the Kalends folder, together with the feed cache, `logs/` and `backups/`. That's the default and the safest place.

To keep them somewhere else, for example a SyncThing folder, open **Settings › This computer › Settings folder**, type a full path (`~/SyncThing/Kalends/Settings`), tick the box under the warning and press **Move settings and restart**. Kalends copies what isn't there yet, uses any settings already there (so a second computer picks up synced settings instead of overwriting them), deletes nothing, and restarts into the new folder. **Back to Kalends' own folder** undoes it: the settings in use go back, and the old copies left there are saved to `backups/` first. `kalends settings-folder [PATH | --default]` does the same from a terminal (then restart Kalends). The choice is stored in `settings_location.json` in the Kalends folder, one per computer and ignored by git; the `KALENDS_SETTINGS_DIR` environment variable overrides it.

Before you do: anyone who can open that folder, on any device it syncs to, can read your calendar links, and only one computer should run Kalends from it at a time. Two copies would overwrite each other's changes and both answer your share links.

### Optional extras

- **Start even before anyone signs in (Windows):** if the PC sometimes reboots and sits at the sign-in screen, run `scripts\windows\start-before-login.ps1` from an administrator PowerShell.
- **Turn it off:** `scripts\windows\uninstall.ps1` (Windows) stops Kalends and its auto-start and removes its shortcuts; on macOS/Linux, `.venv/bin/kalends autostart off` and `.venv/bin/kalends shortcut off` do the same. Your files stay put.
- **Install without questions:** `Install Kalends.cmd -Shortcut` or `-NoShortcut` (Windows), or `KALENDS_SHORTCUT=yes` / `no` before `./scripts/unix/install.sh` (macOS/Linux), answers the shortcut question in advance.
- **Prefer a terminal?** Everything the installer and the This computer page do is also a `kalends` command (below).

### Getting your feed links

Each calendar has a private link that apps can read. Treat these like passwords.

| Provider | Where to find the link |
| --- | --- |
| **Google Calendar** | Settings ⚙ → Settings → pick the calendar under "Settings for my calendars" → *Integrate calendar* → **Secret address in iCal format**. ([help](https://support.google.com/calendar/answer/37648)) |
| **Outlook.com / Microsoft 365** | Settings ⚙ → Calendar → Shared calendars → **Publish a calendar** → choose the calendar and the most detailed option → Publish → copy the **ICS** link. ([help](https://support.microsoft.com/en-US/Outlook/share-your-calendar-in-outlook-com)) |
| **iCloud** | Calendar on Mac → hover the calendar → Share → tick **Public Calendar** → copy the link (iPhone: Calendars → ⓘ → Public Calendar → Share Link). `webcal://` links work as-is. ([help](https://support.apple.com/guide/calendar/icl32362)) |

Publish with full details. Kalends does the filtering, so it needs the full data to work with. Work and school accounts sometimes disable these options; if so, ask your IT admin.

If a link ever leaks, reset it at the source: Google has a **Reset** button, Outlook lets you unpublish and republish, and iCloud lets you turn public sharing off and on. Then paste the new link under **Calendars → Edit**.

### Sharing and revoking

Send the link and the password through different channels (e.g. link by email, password by text). To cut someone off, open their audience and press **Make a new link** (and change the password). The old link and every existing sign-in stop working at once.

With **People**, each person gets their own link instead, so cutting off one person (or letting their link expire on a date) leaves everyone else's link alone. "Last viewed" times are kept in `state.json` beside your config, never in `config.yaml`.

**Testing a link from outside:** under Settings › This computer, **Test from the internet** checks your share links the way someone without Tailscale opens them. If a link works there but not on your own laptop with Tailscale switched off, your laptop is still remembering the private Tailscale address: try a phone on mobile data, or clear the browser's DNS cache.

### Your own view

Kalends makes a **My calendar** audience for you automatically; it's first under **Sharing › Audiences** in the menu. It shows every calendar in full detail, including events marked private or caught by privacy rules, with no hours limit. It stays locked (its links say "not found") until you give it a password, which should be different from your settings-panel password.

- **On any device:** its link works like any audience page, so you don't need Tailscale on.
- **Calendars list:** beside the page, every calendar is listed with its colour, grouped by account the way Apple Calendar does (the part of a name before " | ", so "iCloud | Personal" sits under iCloud; Kalends' own calendars under Kalends). Untick one to see your schedule without it, in every view. The choice is kept in that browser and changes nothing else: not your settings, the subscription link, downloads or anyone else's page. On a phone, tap **Calendars** to open the list.
- **On your phone's calendar:** its subscription link merges Google, Outlook, iCloud and your Kalends calendars into one. Under *What you see*, leave out calendars your phone already has so they don't show twice, or take a calendar off the page entirely.

### Kalends calendars

On **My calendars**, make a calendar (say, "Plans" or "Office hours") and add events: timed or all day, one-off or repeating, with a place and notes. Mark an event **show as free** so it doesn't block meeting times, or **private** so everyone sees just "Busy". Skip a single date of a repeating event from its page.

They behave like any other calendar: set who sees them on **Who sees what**, put them in groups, and they count for open times. Each is a standard `.ics` file in `local-calendars/` beside your settings (included in update backups). **Create a subscription link** on a calendar's page to add it to your phone or share it; that link shows every event in full, so use an audience to share more carefully. Events are edited in the panel; phones show subscriptions read-only.

### Meeting requests

Turn on **Meeting requests** on an audience's page. Its shared page then gets a **Request a meeting** button that leads to:

- **Open times** to pick from, inside the hours you choose (by default the audience's hours, else weekdays 9–5), at least a day ahead and up to two weeks out (both adjustable), in the viewer's own time zone; and/or
- **Suggest another time**, for when none of those work.

Requests wait under **Meetings › Requests** in the panel, where you accept, decline, or propose a new time, with an optional message. Or choose **Book it straight away**: picked open times are confirmed at once (suggested times still wait for you).

**Meeting links and booked meetings.** On the audience's page, add your Zoom personal room, a standing Teams meeting or a Google Meet link (or a room). It's only revealed once a meeting is confirmed: on the requester's status page ("Join the meeting"), in the confirmation email and in the calendar file. You can change it per meeting when accepting. To give every booking its own meeting instead, see [Video calls](#video-calls) below. Choose a Kalends calendar under **Add confirmed meetings to** and every confirmed meeting is added there (and removed if either of you cancels), so it shows on your pages and, through that calendar's subscription link, on your phone.

**Public booking page.** Tick **Also offer a public booking page** for a separate link (no password, open times only) to put in an email signature or on a website. Kalends can't write to Google, Outlook or iCloud, so either let it add meetings to a Kalends calendar (below) or use **Add to my calendar** (a one-event file your calendar app opens). The requester gets a private status page where they can see your answer, accept a new time, add the meeting to their calendar, or cancel. Waiting and accepted requests keep their time off the open list so nobody double-books you.

Open times are worked out from every calendar except ones you mark on the Requests page as never making you busy (holidays, birthdays), with an optional buffer between meetings. Events marked "free" never block time. Requests are kept in `requests.json` beside your config. There's a limit on how many requests one link or one network address can send.

### Video calls

The **Video calls** page connects Kalends to **Zoom**, **Microsoft Teams**, **Google Meet**, **Webex** and **Jitsi Meet**, so each booking gets a brand-new meeting with its own link, instead of everyone sharing your personal room. Then, under **Meeting requests** on an audience's page, tick which services that audience may choose from. The person booking picks one (or, if you tick only one, it's used for everyone). The link appears for them only once the meeting is confirmed, and cancelling deletes the Zoom, Teams or Webex meeting. When accepting by hand you can still paste a different link instead. If a meeting can't be made, Kalends sends your fixed link (if you set one) and shows you why on the Requests page.

Zoom, Teams, Google Meet and Webex each need a small developer app that belongs to you, so no outside server is involved; Jitsi Meet needs nothing. The panel walks you through it, and **Make a test meeting** checks it works:

| Service | What you make | Sign-in | Notes |
|---|---|---|---|
| **Zoom** | A *Server-to-Server OAuth* app at marketplace.zoom.us with the `meeting:write:meeting:admin` and `meeting:delete:meeting:admin` scopes | None: paste the account ID, client ID and secret | Free Zoom plans limit meetings with 3+ people to 40 minutes. |
| **Microsoft Teams** | An app registration in Microsoft Entra with *Allow public client flows* on and the delegated `OnlineMeetings.ReadWrite` permission | Once, with a code at microsoft.com/devicelogin | Work or school accounts only; Microsoft doesn't offer this for personal accounts. Your organisation may need to approve the app. |
| **Google Meet** | A Google Cloud project with the Meet REST API on, a *Web application* OAuth client (with the redirect address the panel shows), and the consent screen published "In production" | Once, with Google | Google warns the app is unverified; it's yours, so continue. Meet links can't be deleted, so a cancelled one just goes unused. |
| **Webex** | An *Integration* at developer.webex.com with the redirect address the panel shows and the `meeting:schedules_read` and `meeting:schedules_write` scopes | Once, with Webex | Needs a Webex account that includes Meetings. |
| **Jitsi Meet** | Nothing | None | Each booking gets a new room with a long random name on meet.jit.si (or your own Jitsi server). On meet.jit.si the first person in, you, signs in with Google, GitHub or Facebook; guests don't need an account. |

Client secrets go in `.env`; the sign-ins are kept in `video-accounts.json` beside your config, which git ignores and update backups include. Kalends renews them about once a week, so they don't lapse when nobody books for a while.

### Notifications

**Settings › Notifications** has two halves: what Kalends tells you about, and the ways it can reach you.

| Message | What sets it off |
| --- | --- |
| **Meeting requests** | A request arrives, is booked, cancelled, or a new time is accepted or declined |
| **School calendar** | Your school changes its academic calendar (see School mode) |
| **Event reminders** | A few minutes before your events (pick how long, and optionally which calendars). Off until you switch it on |
| **Morning summary** | The day's events at a time you choose. Off until you switch it on |
| **Calendar problems** | A calendar hasn't updated for an hour (adjustable), comes back with no events, or is fine again |
| **Link activity** | A link is opened, or added to a calendar app, for the first time; a person's link is about to end; too many wrong passwords on a link |
| **Calendar changes** | Events added, moved or cancelled on calendars you pick: best for calendars other people edit |

A table of ticks decides which of these go to which way of reaching you. By default everything goes everywhere, except reminders (phone and browser only) and the morning summary (no Discord).

| Way | You need | Setup |
| --- | --- | --- |
| **Phone** | the free [ntfy](https://ntfy.sh) app | Kalends suggests a random topic; subscribe to it in the app. Tapping a notification opens the settings panel (with Tailscale on). |
| **Browser** | a browser on your computer or phone | Press **Turn on notifications in this browser** in each browser you want them in. On iPhone and iPad, add the settings panel to your Home Screen first and turn them on from there. Messages are encrypted so only that browser can read them. |
| **Email** | an email account with SMTP | For Gmail: turn on 2-Step Verification, create an app password, use `smtp.gmail.com`, port 587. Proton Mail Bridge on the same computer: `127.0.0.1`, Bridge's SMTP port (usually 1025, not the IMAP one), STARTTLS, and the username and password from Bridge on that computer (each computer's Bridge has its own password). Can also email requesters a confirmation and your answer, with a calendar file. |
| **Discord** | a server you manage | Channel settings › Integrations › Webhooks › New Webhook › Copy Webhook URL. |

Each has a **Send a test** button. Topics, passwords, webhook links and the browser-notification signing key are stored in `.env`, never in `config.yaml`. Your browsers are listed on the page (with **Remove**); a browser that turns notifications off is forgotten by itself.

#### Alerts for the people you share with

On an audience's **Alerts** tab, tick **People can turn on alerts**. Its pages then get a **Get alerts** link at the bottom, where viewers choose:

- **what**: when plans change (added, moved or cancelled in the next 14 days, adjustable), and reminders before events (10 minutes to a day, their pick);
- **how**: notifications in their browser (no app; on iPhone from a Home Screen bookmark), **email** (they confirm their address first; needs your email set up), or the **ntfy app** (Kalends makes a private topic for them).

Alerts only ever say what that audience can see: a busy-only audience hears "Busy" with no titles, and busy blocks get no reminders. Times are in the viewer's own time zone. Each alert carries a link to change or stop it, and the Alerts tab lists who has them, with **Stop**. Making a new link, changing the password, a person's link ending, or switching alerts off stops the alerts that came through it. Nobody gets more than 25 a day.

Who gets alerts and where is kept in `alerts.json`, and what was already said (so nothing repeats after a restart) in `alerts-state.json`, both beside your config. Git ignores them and update backups include them.

### Website widget

On an audience's page, turn on **Website widget** and copy the embed code into your site:

```html
<iframe src="https://your-pc.your-tailnet.ts.net/w/…" title="My availability" loading="lazy"
        style="width:100%;max-width:640px;height:340px;border:0;border-radius:10px"></iframe>
```

It shows busy blocks for the next days (no titles, no calendar names) in the visitor's time zone, plus a **Request a meeting** button when requests are on. List the sites allowed to embed it, or leave the list empty to allow any. It has its own link, separate from the audience's, so publishing it never reveals the audience's page; **Make a new widget link** retires the old one.

### School mode

On **School**, switch it on and paste the link to your school's academic calendar, or type in each term's first and last day, then its breaks and exam weeks. The link can be a calendar feed (.ics or webcal://) or, if that's all your school publishes, the web page with its table of dates (for example the University of Akron's registrar page). **Check link** shows what Kalends would read before you save.

Kalends works out the terms from names like "Start of term", "Classes begin", "Last day of classes", "Thanksgiving recess", "University closed" and "Final examinations". It understands tables with a Term column, a heading or a row per term, and one column per academic year ("2026-2027") or term ("Fall 2026"). Shorter sessions inside a term (a 1st 8-week session and its exams) don't change the term, a holiday on which "classes are held" isn't treated as a day off, and a year that's obviously one off (a Spring 2027 date typed as 2026) is corrected and flagged.

**What Kalends read** lists every date it found and what it used it for. If one is wrong for you, **Ignore** it and Kalends works the terms out without it, in every year. Use **Copy these so I can edit them** to turn the terms into typed-in ones you can edit; typed-in terms always win.

Kalends checks the calendar for changes (web pages every few hours, since they don't say when they change). When the school moves a date or adds a new year, the School page and the Overview say what changed, and you get a notification if you've set one up on **Notifications**. Terms that are over stay known after they drop off the school's page. What it read last is kept in `school-state.json` beside your config.

Then tick the calendars that hold your classes. During breaks and between terms their events are hidden (handy when a class series runs straight through Thanksgiving), and viewers see the term, the week number and break days. Untick **Show viewers** to keep the term info to yourself.

**School dates calendar** turns dates from the school's calendar into all-day events of their own. Tick the ones you care about (add, drop and withdraw deadlines, the graduation application, commencement, grades due, or any term date); each tick covers that date in every term and year the page lists. If the page has a Career column, choose graduate dates, undergraduate dates or both. Kalends keeps them on a calendar named **School dates** (in `local-calendars/` beside your config, rewritten when the school's page changes), which starts out hidden from every audience except your own **My calendar**: choose who sees it on the Sharing pages, as with any calendar.

## Detail levels

| Level | The viewer sees |
| --- | --- |
| `full` | title, time, location, notes |
| `title` | title and time |
| `label` | the calendar's label (e.g. "Class") and time |
| `busy` | an anonymous "Busy" block |
| `hidden` | nothing |

## Editing config by hand (optional)

Everything the panel does is stored in `config.yaml`, with secrets in `.env` referenced as `${NAME}`. Hand edits are fine; a running Kalends picks them up on its own, and if an edit is invalid it keeps the previous settings and shows the error in the panel. See the commented [config.example.yaml](config.example.yaml).

## Commands

Run these from the Kalends folder as `.venv\Scripts\kalends …` (Windows) or `.venv/bin/kalends …` (macOS/Linux).

| Command | What it does |
| --- | --- |
| `kalends open` | open the settings panel, starting Kalends in the background if needed |
| `kalends service` | run in the background, logging to `logs/kalends.log` (what auto-start runs) |
| `kalends serve` | run in this window, printing to the screen; `--no-admin` skips the panel |
| `kalends autostart on\|off\|status` | start automatically when you sign in |
| `kalends shortcut on\|off\|status` | a shortcut that opens the settings panel: on the desktop (Windows), in Applications (macOS) or in the apps menu (Linux) |
| `kalends init [--setup-later]` | create `config.yaml` + `.env` for a fresh setup |
| `kalends admin-password` | set or reset the settings-panel password |
| `kalends set-base-url URL` | set the public address used in share links |
| `kalends settings-folder [PATH \| --default]` | show or change where `config.yaml`, `.env` and the other settings files are kept (then restart Kalends) |
| `kalends check` | validate config and fetch every feed; exit code 0 = all OK |
| `kalends preview -a NAME [-w YYYY-MM-DD]` | print what an audience sees for a week |
| `kalends links` | print each audience's links |
| `kalends new-slug` / `new-secret` / `hash-password` | generate values for hand-edited configs |

All commands take `-c path/to/config.yaml` (default `./config.yaml`) and `-e path/to/.env` (default: beside the config). If `settings_location.json` sits beside that config, they follow it to the settings folder.

## Good to know

- Feeds refresh every 10 minutes by default (Settings). Google and Outlook may themselves update their published feeds only every few minutes to hours, so very recent changes can take a while to show up.
- If a feed fails, Kalends keeps showing the last good copy; the Overview shows which calendar has a problem.
- All-day events at the `busy` level are hidden by default (they're usually birthdays and reminders). There's a checkbox per audience to show them.
- Events marked "show as free" never appear as Busy, only at `title`/`full`.
- Already share a calendar with someone directly (say, an iCloud calendar with your partner)? On their audience's page, leave it out of the subscription so its events don't show up twice in their calendar app.
- Click or tap any event to see its full title and details (whatever that viewer is allowed to see).
- Zoom, Teams and Google Meet meetings are made with your own accounts through your own developer apps. Kalends only asks permission to create (and for Zoom, Teams and Webex, delete) meetings, nothing else.
- The calendar-subscription link works without the password (calendar apps can't sign in), so treat it like the password, or turn subscriptions off for that audience.
- Forgot the admin password? On the host, run `kalends admin-password`.
- Something not working? Check `logs/kalends.log` in the Kalends folder. It never contains your feed links.
- Moved or renamed the Kalends folder? Run **Install Kalends** again from its new place. Until you do, Kalends can't find its own files and won't start; the installer fixes that and points the auto-start and shortcuts at the new folder.
- Reporting a problem? **Settings → Diagnostics** shows your version, install, system and the last 50 log lines, with calendar links, share links, passwords, keys and sign-in tokens replaced by ***. Press **Copy** and paste it into a [GitHub issue](https://github.com/brandonbtm29/Kalends/issues) or an email.
- Testing over plain `http://127.0.0.1` works in Chrome and Edge. If another browser keeps returning you to a login page, it's refusing the secure cookie over plain http; use the `https://…ts.net` address instead.

## Development

```bash
pip install -e ".[dev]"
pytest
ruff check src tests && ruff format --check src tests
pip install pre-commit && pre-commit install   # secret scanning + lint on every commit
```

The privacy rules live in [`src/kalends/policy.py`](src/kalends/policy.py) as pure functions with no web or network code, so they're easy to test. See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## Support

Kalends is free and open source, and always will be. If it's useful to you:

- **Star the repository** and tell a friend who juggles several calendars.
- **Report bugs and ideas** in [Issues](https://github.com/brandonbtm29/Kalends/issues).
- **Chip in toward development**, once or monthly, whatever amount you like:
  - [GitHub Sponsors](https://github.com/sponsors/brandonbtm29)
  - [Ko-fi](https://ko-fi.com/brandonbtm29)

Shared pages can show a small "Support the project" link at the bottom; it's off unless you switch it on in Settings.

## How this was built

Kalends is written and maintained by Brandon T. McReynolds with the help of an AI coding assistant: it was co-developed with Claude (Anthropic) from the first version, and commits list Claude as a co-author. Brandon directs the work, reviews and tests the changes, and is responsible for the project.

## License

[MIT](LICENSE) © 2026 Brandon T. McReynolds
