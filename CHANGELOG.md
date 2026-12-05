# Changelog

All notable changes to Kalends (called Glimpse until 0.11). Versions follow [Semantic Versioning](https://semver.org/):
while Glimpse is below 1.0, new features bump the middle number and fixes bump the last.

The settings panel checks this repository's GitHub releases for new versions; each release's
notes come from the matching section below.

## [Unreleased]

## [0.17.0] - 2026-12-05

### Added
- **A calendars list on your own page** (My calendar), like the one in Apple Calendar: every
  calendar with its colour and a tick box, grouped by account (the part of a name before " | ",
  so "iCloud | Personal" sits under iCloud). Untick a calendar to see your schedule without it,
  in the day, week, month, quarter and year views; an event that's also on a calendar you kept
  still shows. The choice is kept in that browser and changes nothing else: not your settings,
  the subscription link, downloads or anyone else's page. On a phone the list folds away under
  **Calendars**.

### Changed
- The School dates calendar shows on your own page from the start (you can untick it there);
  every other audience still starts without it.
- **Limiting the settings panel to your Tailscale accounts no longer shuts out the Kalends
  shortcut** on the Kalends computer. The shortcut opens the panel at its own address
  (`127.0.0.1:8001`), which doesn't go through Tailscale, so it never came with an account;
  such visits are now let through (they still need the admin password). Every visit through
  `tailscale serve` still needs a listed account, whatever it claims to be. The Settings page
  says which Tailscale account you're using.

## [0.16.3] - 2026-12-04

### Added
- **School dates calendar.** On the School page, tick the dates from your school's academic
  calendar you want as all-day events (deadlines, graduation application, commencement, any term
  date), and choose graduate dates, undergraduate dates or both when the page has a Career column.
  They go on a calendar named School dates that starts out hidden from every audience. Kalends
  rewrites it when the school changes its page; ignored rows stay out.

### Fixed
- Saving a settings file tries again for a moment when another program has it open, as
  Syncthing can while it syncs the settings folder ("Access is denied" on Windows).
- Mail-server errors and the Email settings say which Proton Mail Bridge to use: the one on this
  computer (each computer's Bridge has its own password), and its SMTP port, not the IMAP one.

## [0.16.2] - 2026-12-02

### Changed
- **The sidebar's sections open and close.** Calendars, Sharing, Meetings and Settings each list
  their pages under them (your audiences sit under Sharing › Audiences), and the arrow beside a
  section shows or hides them. The section you're in opens by itself; a section you open or close
  stays that way in that browser. Narrow screens keep one row of sections, with the pages as tabs.

### Fixed
- When the mail server refuses the sign-in, the message now says what Proton Mail Bridge needs:
  the password Bridge shows, not your Proton password.

## [0.16.1] - 2026-11-25

### Fixed
- **Email through Proton Mail Bridge**, or another mail server on the same computer (`127.0.0.1`,
  `::1`, `localhost`): Kalends now accepts the certificate such a server makes for itself, so
  STARTTLS works. Mail to them never leaves the computer; every other mail server's certificate
  is still checked. The Notifications page says which settings Bridge needs.
- Email errors say what went wrong instead of "Couldn't reach it (SSLError)": a port that doesn't
  use SSL/TLS ("choose STARTTLS instead") or a certificate that isn't trusted.

## [0.16.0] - 2026-11-21

### Added
- **Settings folder** (Settings › This computer): keep `config.yaml`, `.env` and the files beside them
  (meeting requests, video sign-ins, alerts, school dates, Kalends calendars, the feed cache, logs and
  update backups) in another folder, such as a SyncThing folder, instead of the Kalends folder (still
  the default). The page warns that `.env` holds your calendar links and secrets and that only one
  computer should run Kalends from a shared folder. Files already in the new folder are used, not
  overwritten; nothing is deleted; Kalends restarts into the new folder by itself. Going back to the
  Kalends folder puts the settings in use back there, after saving the old copies to `backups/`.
  Auto-start and the shortcuts keep working, because Kalends reads the choice
  (`settings_location.json`, one per computer) each time it starts. `KALENDS_SETTINGS_DIR` overrides it.
- `kalends settings-folder [PATH | --default]`: the same from a terminal.

## [0.15.0] - 2026-11-17

### Added
- **Notifications for much more than meeting requests**, each switched on and routed on its own:
  - **Event reminders** a few minutes before your events (you pick how long, and which calendars).
  - A **morning summary** of the day's events at a time you choose.
  - **Calendar problems**: a calendar that hasn't updated for an hour (adjustable), comes back with
    no events, or is fine again.
  - **Link activity**: the first time a link is opened or added to a calendar app, a person's link
    about to end, and too many wrong passwords on a link.
  - **Calendar changes**: events added, moved or cancelled on calendars you pick, such as ones
    other people edit.
- **What goes where**: a table on the Notifications page decides which kinds of message go to your
  phone, browser, email and Discord.
- **Browser notifications**, for you and for people you share with. They work in any modern
  browser, including iPhone and iPad from a Home Screen bookmark, and are encrypted so only that
  browser can read them. Kalends makes its signing key itself and keeps it in `.env`.
- **Alerts for the people you share with.** An audience's new **Alerts** tab lets its viewers turn
  on alerts from a **Get alerts** link at the bottom of its pages: when plans change and before
  events start, by browser notification, email (after they confirm their address) or the ntfy
  app. Alerts show only what that audience can see, in the viewer's own time zone, and every alert
  links to a page to change or stop it. The Alerts tab lists who has them and can stop any of them.
- Shared pages and the settings panel can be added to a phone's Home Screen as an app.

### Changed
- **Notifications** moved from Meetings to Settings, since it now covers everything.
- Making a new link, changing the password or switching alerts off stops the alerts turned on
  through the old link; a person's alerts stop when their link ends.
- Update backups now also include `school-state.json`, `alerts.json` and `alerts-state.json`.

### Notes
- New dependency: `cryptography` (for encrypting browser notifications). Updating installs it.
- A calendar that suddenly comes back empty is reported as a problem, and nobody is told its
  events were cancelled.

## [0.14.0] - 2026-11-02

### Added
- **School calendars on a web page.** Schools that don't offer a calendar feed, like the University
  of Akron, can now be read from the registrar's page with the table of dates. Kalends reads
  tables with a Term column, a heading or a row per term, and one column per academic year
  ("2026-2027") or term ("Fall 2026"), with dates written in all the usual ways ("Oct 12-18, 2026",
  "Mar 1-Mar 7, 2027", "8/24/2026", "Monday, August 24"). Rows without a date yet ("TBD",
  "Mid-March") are skipped until the school fills them in.
- **Smarter reading of terms**, for feeds and pages alike: shorter sessions inside a term (a
  1st 8-week session and its exams) no longer start a new term or show as finals week; holidays
  on which classes are held (such as a staff-only Veterans Day) no longer pause your classes;
  "University closed" days are marked as closed; "Start of term", "sessions begin" and "Final
  instructional day" are understood; and break names are tidied ("Thanksgiving recess" rather
  than "Thanksgiving recess beginning at 4:00pm on Wednesday").
- **Typo correction.** When a column says which academic year it's for and a date's year is one
  off (a Summer 2027 deadline typed as 2026), Kalends uses the right year and says so.
- **What Kalends read**, on the School page: every date from the school's calendar, what it was
  used for (term starts, break, campus closed, exam week, shorter session, classes held...), and
  the typos it corrected. **Ignore** leaves a row out, in every year; **Use again** brings it back.
- **Changes are noticed.** When the school moves a date, adds a year or drops one, the School page
  and the Overview say what changed ("Spring 2027: Spring recess now Mar 15–21, 2027 (was
  Mar 22–28, 2027)") until you press **Got it**, and a notification goes out if you've set one up.
  Terms that are over are kept after they drop off the school's page. Web pages are checked every
  few hours, since they don't say when they've changed.
- If the school's page is briefly broken (maintenance, a redesign), Kalends keeps using what it read
  before instead of losing your terms, and tells you. A PDF link gets a clear message.

### Fixed
- After saving something on a page section (such as **Terms** on the School page), the panel now
  scrolls back to that section and shows the "Saved" message.
- A settings-panel test about rule previews no longer fails once the test calendar's week is in
  the past.

## [0.13.0] - 2026-11-01

### Added
- **A Kalends shortcut.** The installer now asks whether you'd like one: on your desktop
  (Windows), in your Applications folder (macOS) or in your apps menu (Linux). It opens the
  settings panel, starting Kalends first if it isn't running. Running the installer again keeps
  an existing shortcut pointing at the right folder, even after the folder is moved or renamed.
  `kalends shortcut on|off|status` adds or removes it any time, and `-Shortcut` / `-NoShortcut`
  (Windows) or `KALENDS_SHORTCUT=yes|no` (macOS/Linux) answers the question in advance.
- On Windows, the desktop shortcut and the Start menu entry use the Kalends icon.

### Fixed
- The `backups/` folder that updates make (it holds copies of `config.yaml` and `.env`) is now
  ignored by git, so it can't be committed by accident.
- The README now says what to do after moving or renaming the Kalends folder: run the installer
  again.
- Running the test suite on Windows no longer overwrites the Start menu's **Kalends settings**
  shortcut with a broken file.

## [0.12.1] - 2026-10-29

### Fixed
- **Diagnostics** also hides each meeting request's video link and meeting ID (a Jitsi room
  name is the meeting's only lock) and the code of a Teams sign-in that hasn't finished yet.
- **Copy buttons** in the settings panel no longer fail silently when the browser blocks clipboard
  access: they fall back to the older copy method, and if that's blocked too, they leave the text
  selected and say "press Ctrl+C or ⌘C".

## [0.12.0] - 2026-10-28

### Added
- **Diagnostics** at the bottom of Settings: your Kalends version, how it's installed, the
  operating system and Python, where the settings and log are, and the last 50 lines of the
  log, with a **Copy** button for a GitHub issue or an email. Calendar links, share and booking
  links, passwords, keys, notification and video-call logins, sign-in tokens and request status
  links are replaced with ***. Like the rest of the panel, it needs the admin password.

## [0.11.0] - 2026-10-22

### Changed
- **Glimpse is now Kalends.** The Kalends were the first day of each month in the Roman
  calendar, and the word "calendar" comes from them. The panel, shared pages, emails,
  notifications, installers and the command (`kalends`) all use the new name, and the
  repository is now github.com/brandonbtm29/Kalends.
- **Nothing breaks when you update.** Share links, people's links, phone subscriptions,
  sign-ins, booked meetings and settings all carry on as before. The old `glimpse`,
  `glimpse-service` and `glimpse-open` commands still work. On Windows, the next start swaps
  the *Glimpse* startup shortcut and Start menu entry for *Kalends* ones; on macOS and Linux
  the existing auto-start keeps working as it is.
- New secrets in `.env` start with `KALENDS_`; existing `GLIMPSE_` ones keep working.
- The log file is now `logs/kalends.log`.

## [0.10.0] - 2026-10-20

### Added
- **Your own view (My calendar)**: an audience Glimpse makes for you automatically, first under
  Sharing. It shows every calendar in full, including private events and ones caught by privacy
  rules, with no hours limit, on a page that works without Tailscale. Its subscription link
  merges all your calendars into one for your phone; leave out the ones your phone already has.
  It stays locked until you give it its own password, and it can't be deleted or shared with
  people. The Overview reminds you to switch it on.

## [0.9.0] - 2026-10-19

### Changed
- **A shorter settings menu**: five sections instead of fourteen links, with tabs across the top
  of each section. **Calendars** (Connected, My calendars, School), **Sharing** (Audiences,
  People, Privacy rules, Preview), **Meetings** (Requests, Video calls, Notifications) and
  **Settings** (General, This computer). *Setup* is now **Settings › This computer**. On phones
  the menu takes two short rows instead of six. Page addresses haven't changed, so bookmarks
  still work.
- **The audience page is split into tabs**: Link & access, What they see, Meeting requests and
  Website widget, instead of one very long page. Saving brings you back to the same tab.

### Fixed
- The Requests page no longer says accepting doesn't change your calendars (it adds the meeting
  to the audience's Glimpse calendar when one is chosen).

## [0.8.0] - 2026-10-19

### Added
- **Webex**: a new Webex meeting for each booking, deleted again if the booking is cancelled.
  Connect it on **Video calls** with your own Webex integration and a one-time sign-in.
- **Jitsi Meet**: a new room with a long random name for each booking, with nothing to set up.
  Uses meet.jit.si by default, or your own (or your school's) Jitsi server.
- Sign-ins for Google Meet, Teams and Webex are renewed about once a week, so they don't
  expire when nobody books for a while.

### Fixed
- A garbled sentence in the Google Meet setup help on the Video calls page.

## [0.7.0] - 2026-10-19

### Added
- **A new online meeting for every booking**, on **Zoom**, **Microsoft Teams** or **Google Meet**
  (new **Video calls** page). Each confirmed meeting gets its own link, shown to the requester
  only once it's confirmed, and cancelling deletes the Zoom or Teams meeting. Connect each
  service once with your own developer app; step-by-step help and a "Make a test meeting" button
  are on the page. Zoom uses a Server-to-Server OAuth app (no sign-in); Teams signs in with a
  code (work or school accounts); Google Meet signs in with Google.
- **The person booking chooses the service**: per audience, tick which services are offered. With
  one ticked it's used for everyone; with several, the request form asks "How would you like to
  meet?".
- When accepting by hand you can make the new meeting or paste a link of your own instead.
- If a meeting can't be made, your fixed link (if any) is sent instead and the Requests page says
  why.
- Donation links: GitHub Sponsors and Ko-fi in the README's Support section and the repository's
  Sponsor button.

### Notes
- Sign-ins are kept in `video-accounts.json` beside your config (git-ignored, included in update
  backups). Client secrets go in `.env` like other secrets.

## [0.6.0] - 2026-10-19

### Added
- **Glimpse calendars** (new **My calendars** page): make calendars right in Glimpse, with no
  Google, Outlook or iCloud account. Add, edit and delete events: timed or all day, repeating
  (daily, weekdays, weekly, every 2 weeks, monthly, yearly, with an end date), with a place,
  notes, "show as free" and "private". Skip single dates of a repeating event. They work like any
  calendar (detail levels, groups, rules, open times) and are plain .ics files in
  `local-calendars/` beside your settings, included in update backups.
- **Share a Glimpse calendar** with its own subscription link (full details) for your phone or
  someone else's calendar app. Make a new link or stop sharing at any time.
- **Instant booking**: per audience, picked open times can be booked straight away instead of
  waiting for you. Suggested times still need your OK.
- **Confirmed meetings go onto a Glimpse calendar** automatically, and come off it again when
  either side cancels.
- **Meeting links**: set your Zoom, Teams or Google Meet link (and/or a room) per audience, and
  change it per meeting when you accept. It's shown only after a meeting is confirmed: on the
  requester's page with a "Join the meeting" button, in the confirmation email and in the
  calendar file.
- **Public booking page**: a separate link per audience that shows only open times, with no
  password, for an email signature or website.
- **Cancel a confirmed meeting** from the Requests page; the other person is told by email.

## [0.5.1] - 2026-10-19

### Added
- **Click an event for its details**: on every view (and in the settings preview), click, tap
  or press Enter on an event to see its full title, time, location, calendar and notes in a small
  window. It shows only what that viewer may already see; busy blocks stay "Busy".
- **Leave calendars out of a subscription**: on an audience's page, pick calendars to leave out
  of its calendar-app subscription, such as a calendar you already share with them in iCloud or
  Google. Their events no longer show up twice in the viewer's calendar app; the Glimpse page
  still shows them.

## [0.5.0] - 2026-10-17

### Added
- **Meeting requests**: an audience can ask for a meeting from its shared page, either by picking
  one of your open times (a day, then a time, in their own time zone) or by suggesting one. You
  accept, decline or propose another time on the new **Requests** page. Requesters get a private
  status page to follow the answer, accept a new time, add the meeting to their calendar or
  cancel. Open times come from all your calendars, so hidden events still block the time without
  revealing anything about it. Set lengths, bookable hours, notice and how far ahead per audience.
- **Notifications** by phone (ntfy), email (SMTP) and/or Discord, each switched on separately,
  with a test button. Email can also send requesters a confirmation and your answer with a
  calendar file. Secrets are kept in `.env`.
- **Website widget**: an embeddable free/busy view of the next days (no titles) with an optional
  "Request a meeting" button. It has its own link and a list of sites allowed to embed it.
- **School mode**: terms, breaks and exam weeks, typed in or read from your school's academic
  calendar feed. Viewers see "Fall 2026 · Week 7" and break days; class calendars pause over
  breaks and between terms.
- **Support Glimpse**: a Support section in the README, a one-time note in the panel once setup is
  done, and an optional, off-by-default "Support the project" link on shared pages.
- A "How this was built" section in the README.

### Fixed
- Date ranges spanning the same month in different years (e.g. an audience's browse range of a
  year either way) showed only one year.

## [0.4.1] - 2026-10-13

### Added
- **Day view** for audiences: one day at a time, with previous/next day and Today. Tick "Day" on
  an audience's page to offer it (new audiences get it by default).
- **Emoji as calendar shapes**: pick one of 20 emoji, or type your own, as a calendar's or
  group's marker.
- **Suggested privacy rules, on by default**: new setups start with rules that turn health,
  job-search, and money/legal events (doctor, therapy, interview, bank, lawyer…) into a plain
  Busy block. Existing setups without any rules get them on upgrade (settings format 2, with a
  `config.yaml.v1.bak` backup); otherwise the Rules page offers "Add suggested rules".
- **"Don't apply to"** on each rule: exempt chosen audiences (e.g. your partner).
- **Drag-and-drop groups** on the Calendars page: drag a calendar card into a group lane (or
  use its Move menu on a phone). Group settings fold away under each lane.
- **About Glimpse** on shared pages: a fold-out explaining what the viewer is looking at, and a
  footer link for people who want to share their own schedule the same way.

### Changed
- **Distinct colours**: 12 colours instead of 8, and each new calendar gets one that isn't in
  use yet. "Give every calendar its own colour" on the Calendars page fixes existing repeats.
- Excel links say what they download ("Download this week (Excel)" / "this month"), and the
  day view offers its whole week. Shared pages print cleanly (Share > Print > Save as PDF on
  a phone).

## [0.4.0] - 2026-10-13

### Added
- **Shapes for calendars**: give a calendar (or group) a small shape (circle, triangle, star…)
  shown in the corner of its events and in the legend, so calendars differ by more than colour.
- **Group names for an audience**: an audience can see "Work" instead of the individual
  calendars in that group. Groups can have their own label, colour and shape.
- **Audiences at a glance** on Who sees what: a card per audience (people, views, hours) with
  Manage, Preview and Copy link, plus each audience listed under Who sees what in the sidebar.
- **Welcome banner** on shared pages with the Glimpse logo: "Welcome, Alex! Brandon's schedule,
  shared with you through Glimpse" (uses your first name from Settings).
- **Live refresh** on Overview: each calendar shows a spinner, then a tick or a cross with the
  problem, and a Stop button.
- **Browse limits** can be 0 to 104 weeks, or **All**. Calendar-app subscriptions still cover
  at most about two years ahead and one back.
- **Protection against conflicting saves**: if settings were changed from another device after
  you opened a page, saving it is refused (nothing is overwritten) and you're asked to reload.

### Changed
- The legend lists every calendar the audience can see by name, faded when it has nothing in
  the period shown, instead of only calendars with events that week.
- A fifth wrong password now locks that device out straight away for 15 minutes (was: a sixth
  try within one minute), and the message says how long to wait and warns before the last try.

### Fixed
- The Calendars page's browser-tab title contained the whole Groups section.

## [0.3.1] - 2026-10-13

### Changed
- New audiences can switch between all four views (week, month, 3 months, year) by default.
  Audiences saved before 0.3.1 keep their settings: tick the views on the audience's page.
- The audience page explains that a single ticked view means no view switcher.

## [0.3.0] - 2026-10-12

### Added
- **People**: personal links (`/p/<link>`) inside an audience. Move someone between audiences,
  give their link an end date, switch it off, or make them a new link without touching anyone
  else's. Each person can use the audience's password, their own, or none, and gets their own
  calendar-app subscription. "Last viewed" is shown in the panel (kept in `state.json`).
- An audience's shared link can be switched off once everyone has a personal link.
- **Time zones**: viewers can show times in their own zone (offered automatically, or picked from
  a list) or yours. Hour limits stay on your clock; all-day events keep their date. Audiences can
  have a default zone, and Settings has an optional first name ("Show Brandon's time").
- **Month, 3-month and year views**, chosen per audience with a default. The longer views are heat
  maps of busy hours (never titles) plus multi-day stretches at the audience's level. Month view
  downloads as Excel. Preview shows every view.
- **Calendar groups**: one level for several calendars, with per-calendar exceptions.
- **Privacy rules**: keywords (whole word, any case or accent) that make matching events Busy or
  hidden for everyone, with a preview of the upcoming events each rule catches.
- **Duplicate merging**: an event on several of your calendars shows once; the strictest
  privacy setting on any copy wins.
- **Updates**: the panel shows the running version, checks GitHub for new releases once a day,
  and can update a git-based install in one click (with a backup and automatic rollback).
- **Test from the internet** on the Setup page checks share links the way an outside visitor
  reaches them.
- `config_version` in `config.yaml`, so future releases can upgrade your settings automatically.

## [0.2.0] - 2026-10-12

### Added
- Settings panel in the browser: add calendars, choose who sees what, preview each audience,
  set passwords, all saved to `config.yaml` / `.env` with backups and applied live.
- One double-click installer for Windows and macOS, first-run setup in the browser, Tailscale
  Serve/Funnel set up from the panel, and start-at-sign-in without administrator rights.
- macOS and Linux support (launchd / systemd user services).

## [0.1.0] - 2026-10-12

### Added
- Merge Google, Outlook/Microsoft 365 and iCloud calendars from their ICS links.
- Audiences with their own link, optional password, and a detail level per calendar
  (full, title, label, busy, hidden), plus day/hour limits.
- `#private` and `#hide` tags and Outlook/Google private events respected for everyone.
- Week page for desktop and phone, Excel download, and a subscribe-able filtered ICS feed.

[Unreleased]: https://github.com/brandonbtm29/Kalends/compare/v0.15.0...HEAD
[0.15.0]: https://github.com/brandonbtm29/Kalends/compare/v0.14.0...v0.15.0
[0.14.0]: https://github.com/brandonbtm29/Kalends/compare/v0.13.0...v0.14.0
[0.13.0]: https://github.com/brandonbtm29/Kalends/compare/v0.12.1...v0.13.0
[0.12.1]: https://github.com/brandonbtm29/Kalends/compare/v0.12.0...v0.12.1
[0.12.0]: https://github.com/brandonbtm29/Kalends/compare/v0.11.0...v0.12.0
[0.11.0]: https://github.com/brandonbtm29/Kalends/compare/v0.10.0...v0.11.0
[0.10.0]: https://github.com/brandonbtm29/Kalends/compare/v0.9.0...v0.10.0
[0.9.0]: https://github.com/brandonbtm29/Kalends/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/brandonbtm29/Kalends/compare/v0.7.0...v0.8.0
[0.7.0]: https://github.com/brandonbtm29/Kalends/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/brandonbtm29/Kalends/compare/v0.5.1...v0.6.0
[0.5.1]: https://github.com/brandonbtm29/Kalends/compare/v0.5.0...v0.5.1
[0.5.0]: https://github.com/brandonbtm29/Kalends/compare/v0.4.1...v0.5.0
[0.4.1]: https://github.com/brandonbtm29/Kalends/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/brandonbtm29/Kalends/compare/v0.3.1...v0.4.0
[0.3.1]: https://github.com/brandonbtm29/Kalends/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/brandonbtm29/Kalends/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/brandonbtm29/Kalends/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/brandonbtm29/Kalends/releases/tag/v0.1.0
