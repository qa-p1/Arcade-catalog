# Arcade everywhere: takeover prompt (stage 5 onward, on the owner's computer)

Paste everything in the block below into Claude Code on your own computer, in an empty folder. It stands alone.

```text
You are taking over the "Arcade everywhere" plan for the Arcade apps (GitHub owner: qa-p1) on the owner's own
computer. A cloud session did stages 1-4 and 6, most of 7, most of stage 5 (the browser extension, see "Stage 5
so far") and a round of visible UX fixes across the apps (see "UX round"). What's left of stage 5 needs this computer (the Mozilla signing key, the Zen browser, real YouTube). You
continue from here to the end. Work in plain, simple words with the owner. Never ask the owner to paste a secret into the chat.

== The owner's three instructions (read these first; they win over anything below) ==
1. Continue whatever work is left and finish all of it. The steps below are the list, not a fixed order: pick the
   order that makes sense, but don't drop anything.
2. Update Arcade Tools on this computer to its latest version, through Tools' own updater (see "Updating the apps on
   this computer").
3. Leave every other Arcade app on this computer as it is (Box, Lens, Look, Find, Shelf, Wheel, Clipboard): don't
   install, reinstall or update them. The owner updates them from Tools to watch the delta updates happen.

== Where things are ==
Repos (github.com/qa-p1/...): Arcade-Link (the shared library: protocol, offers, helper, design kit, test runner),
Arcade-tools (the hub app; ships the Arcade helper), Arcade-box, Arcade-lens, Arcade-look, Arcade-Find, Arcade-Shelf,
Arcade-wheel, Arcade-clipboard (apps), Arcade-catalog (catalog.json, plans, reports). New at stage 5: Arcade-browser.
The plan: Arcade-catalog/dev/everywhere/PLAN.md (read sections 4.7, 5 and 6 first). The four small prompts this one
includes are in Arcade-catalog/dev/everywhere/LOCAL-PROMPTS.md (A, B, C, D); they are summarised below, follow the
file's exact text when you run them. Clone what you need with `gh repo clone qa-p1/<repo>`.

== Rules (the owner's, all of them hold) ==
1. Commits: `git -c user.name=Claude -c user.email=noreply@anthropic.com commit`. No Co-Authored-By, no session
   links, no "Generated with" lines or footers in commits, PR bodies or comments.
2. Work on a branch and open a PR; never push to main. Never force-push (except --force-with-lease when the remote
   holds only already-merged history).
3. Merge only when every check on the PR's head is green. App repos: merge commit with the head SHA pinned
   (`gh pr merge N --merge --match-head-commit $(git rev-parse HEAD)`; always take the SHA from git rev-parse, never
   type it). Arcade-Link and Arcade-catalog: squash.
4. A failing job gets at most one re-run, and only when the log shows it never ran or the infrastructure failed
   (e.g. a macOS job with 0 steps, no runner name and the annotation "The job was not acquired by Runner of type
   hosted even after multiple attempts" with "Due to capacity constraints, jobs targeting macOS arm64 runners may
   experience longer queue times": GitHub had too few Apple Silicon Macs on 2026-11-23; read the job's annotations
   with `gh api repos/qa-p1/<repo>/check-runs/<job id>/annotations`; or, on 2026-11-24, a desktop smoke job whose
   `apt-get update` reached only packages.microsoft.com, so "Unable to locate package sway" and the job's own
   "sway: command not found"). If the re-run is starved too, wait and push the
   next real change; never an empty commit. "Flake" is not a root cause: find the cause. Never skip,
   quarantine or loosen a test to get green.
5. At most 3 app repos in flight at once. Don't spawn sub-agents.
6. Every app release: tag `vX.Y.Z-rc.N` via the repo's tag.yml workflow (inputs tag, sha; run on main;
   `git push` of tags is refused) → the Release run on that tag → gates.yml on the rc tag (input `previous` = the
   previous stable tag; Tools also takes `update-from` = an earlier rc, a PRERELEASE such as v1.1.3-rc.1: the gate
   stops at its first job if you give it a stable tag) → promote.yml on main
   (input `rc-tag`) → check the stable release is byte-for-byte the rc: AppImage, dmg, setup.exe and SHA256SUMS.txt
   identical; arcade-release.json and manifest.json differ only in channel, tag and notes link; manifest.json.sig
   only in stable → a docs PR (CHANGELOG section dated, docs/v1/PROGRESS.md entry with the run links).
7. Secrets only through `gh secret set NAME --repo ...` typed by the owner in the terminal prompt. The owner's email
   is private: never put it in commits, URLs or requests.
8. Keep disk use sane: don't repeatedly fill and clean the disk; delete a build folder once when it's no longer needed.

== State when the cloud session stopped (2026-11-28) ==
Stable releases: Link v1.1.2 (tag), Tools 1.1.3, Box 1.0.2, Lens 1.1.1, Look 1.1.1, Clipboard 1.1.1, Wheel 1.1.0,
Shelf 1.1.0, Find 1.1.0, all promoted from their rc and checked byte for byte (Find 1.1.0 without its macOS gate:
see "Still open"). Look 1.1.1 and Clipboard 1.1.1 were still going through Release → Gates → Promote when this was
written: if `gh release view --repo qa-p1/Arcade-look` (or Arcade-clipboard) shows only v1.1.1-rc.1, finish that
flow first (gates `previous` v1.1.0), then their docs PRs (CHANGELOG is already dated; STATUS.md and
docs/v1/PROGRESS.md with the run links). Confirm with `gh release view --repo qa-p1/<repo>` (Link: `git ls-remote --tags`) before
you start.
What works today: every app's actions are on its Link 1.1 card (surfaces, ranks, one-click, limits); every app's own
"other apps" list comes from Link's shared offers (catalog rules + the user's pins/hides/defaults); Tools ships the
Arcade helper: file manager menus on Linux (Open With + Files, Caja, Dolphin, Nemo, Thunar), Windows (Explorer,
"Show more options" on 11) and macOS (Finder Quick Actions + Services), and an Everywhere page (pins, output folder,
a default per job). Box (since 1.0.1) shows real progress for every long action (yt-dlp's own bytes/speed/time left, file
bytes, image counts; a moving bar with a note when a step has no measure, never a fixed number) and downloads
HLS/DASH streams 4 pieces at a time (measured 10.4 s → 3.5 s on a server that limits each connection; Box itself
adds no slowdown over plain curl/yt-dlp). The helper (Link 1.1.2, in Tools 1.1.2 and later) keeps "no number" as no number,
runs no-input actions for the browser, and doesn't announce browser jobs twice. The browser extension: see below.

== UX round (cloud session, 2026-11-25..28) ==
The owner asked for changes users actually notice. Shipped (each released through the full flow):
- Box 1.0.2: copy a video link and the Island offers Download video / Get transcript / Get thumbnail (a file link:
  Download file; any other page: Save page, Markdown) and opening one fills the link in without running it; with
  nothing typed the Island shows favourites and recent tools; Box's downloader, transcript and thumbnail cards now
  have the browser-video/browser-audio surfaces, so the extension's right-click on a video or audio offers them.
- Tools 1.1.3: each app's own coloured icon everywhere (was a grey glyph); setup installs all picked apps after ONE
  confirmation ("Install N apps") and ends with "Try your apps" (each app's shortcut, a Try it button); the Arcade
  helper no longer shows as a health problem. The UI shell is 235 KB of its 240 KB budget: the icons load as files and
  the setup screen loads lazily; keep it that way.
- Lens 1.1.1: the first time Lens opens it shows a welcome (what it does, the capture shortcut as keys, Settings /
  Capture now) instead of landing on Settings.
- Look 1.1.1: Settings › File manager notices a GNOME Files that was open before Look was set up and offers
  "Restart Files"; the setup summary is shorter.
- Clipboard 1.1.1: when sync setup can't use the key store, the message tells locked from missing and names what to
  install for this desktop (GNOME Keyring, KDE Wallet with Secret Service, or GNOME Keyring/KeePassXC started with the
  session on tiling compositors). The key still never goes to a plain file.
- Arcade-browser (#4, not released yet: still 0.1.0): Alt+Shift+X opens the popup (NOT Alt+Shift+A: Chrome uses that
  for "focus inactive dialogs" and browser shortcuts win); `a <words>` in the address bar suggests the best action
  and Enter opens its form; the settings page has Test connection (apps, helper, or what to fix).
Not seen on a real desktop yet (check these in step 4 and screenshot them): the Lens welcome on Wayland (Settings is
its own process there and the background instance captures); Look's Restart Files on a real GNOME; Clipboard's
message on a desktop without a keyring; Box's right-click video/audio entries in a real browser with Box 1.0.2; Tools'
one-confirmation setup and Try it buttons with real installs; the extension's Alt+Shift+X and `a` keyword in Chrome,
Firefox and Zen. The extension's e2e still pins Tools 1.1.2 and Box 1.0.1 in test/e2e/apps.json: move it to Tools
1.1.3 and Box 1.0.2 (a PR on Arcade-browser) and add an e2e for the Box video/audio entries.
Local check prerequisites learned on the way: Look's scripts/check needs gstreamer1.0-plugins-bad,
gstreamer1.0-libav and p7zip-full (CI installs them); Clipboard's needs Flutter 3.47.2 (CI's pinned version).

== Stage 5 so far (cloud session, 2026-11-23/24) ==
All merged on main; nothing of the cloud session is waiting in a PR:
- qa-p1/Arcade-browser (#1, #2): helper connection, right-click menus from offers, runs and jobs, the popup (search
  every action and run it on typed text, this tab's address, a picked file, or nothing; pin; live job progress with
  a moving bar when there's no number yet), the settings page, buttons on pages (catalog-driven site buttons such
  as YouTube's Download, the hover button on pictures and videos, in a closed shadow root, real clicks only),
  finished-download notifications, the release workflow (Chromium zip; Firefox .xpi signed unlisted only when
  AMO_JWT_ISSUER/AMO_JWT_SECRET are set, else an unsigned zip; rc tags never go to Mozilla), web-ext lint in CI.
  Tests: unit tests; e2e in Chromium (Playwright) and Firefox 153.7.0esr from Mozilla's archive (its own WebDriver
  BiDi, no Selenium or geckodriver) against the released helper and Box pinned in test/e2e/apps.json (Tools 1.1.2,
  Box 1.0.1; raise them with each release that changes what the extension sees), all green on the runners. The extension's version is still 0.1.0: nothing is released yet.
- Arcade-catalog #22: the catalog's `browser` section (sites, CSS anchors, action; hover settings) with validate.py
  rules and tests. The extension reads it from raw.githubusercontent (12 h), with a built-in copy as fallback.
- Arcade-Link v1.1.2 (#90, #92) and Tools 1.1.2 ship the helper side to users.
What stage 5 still needs (step 2 lists them in full):
- Live results for selected amounts/dates (needs a fast preview method in the helper first).
- "Send to my devices ▸ <device>" listing Clipboard's devices (today Clipboard's own "Send to my devices" offer is
  in the menus, without the device list).
- Box 1.0.2 gives its downloader, transcript and thumbnail the browser-video/audio surfaces; an "Audio only" entry
  on videos still needs a Box card entry (or a preset of the downloader).
- "Test connection" is done (#4); it reads the helper's status. Tools' "Connected" (below) needs the extension to
  ping the helper so the helper can record it.
- Real YouTube, real downloads and Zen on this computer; the AMO keys; the 1.0.0 release.
- Tools' Everywhere page: installing the extension in each browser it finds, doing ~90% of the work itself (step 2.1,
  "Installing it"), and "Connected".
STATUS.md files are current in every repo; each app README has a "Use it from anywhere" section that says the
browser extension "comes in a later update" or "will offer ... when it ships": update those sentences when it ships.

== Updating the apps on this computer (the owner's wish) ==
Update ONLY Arcade Tools on this computer, and only through Tools' own updater (not a fresh download), so the owner
sees the delta update happen. Don't install, reinstall or update any other Arcade app (Box, Lens, Look, Find, Shelf,
Wheel, Clipboard) yourself: the owner updates those from Tools to watch their delta updates. If a step needs a newer
app than the one installed, stop and tell the owner which app and version, and let them update it.
The browser extension is not part of Tools: Tools ships the Arcade helper, which writes the native messaging host
files for the browsers it finds, but the extension itself is installed in each browser (unpacked from a build or,
after its 1.0.0, from the release files). Tools' Everywhere page doesn't show browser install steps or "Connected"
yet (stage 5 below).

== Step 1: GitHub chores and the Zen check (LOCAL-PROMPTS.md prompts A and B) ==
A: (1) delete the 12 merged `claude/sharp-cori-29w5eg-wip-*` branches listed in prompt A after checking each is
fully in main; nothing else. (2) Add the "Update to Arcade Lens 1.0.0 or later" note at the top of Arcade-lens
releases v0.4.1 and v0.4.2. (3) qa-p1/Arcade-browser exists already; check Dependabot alerts are on. (4) The owner creates Mozilla AMO API credentials on the website, then types them into
`gh secret set AMO_JWT_ISSUER --repo qa-p1/Arcade-browser` and `gh secret set AMO_JWT_SECRET --repo qa-p1/Arcade-browser`.
B: find by testing (a probe native-messaging host and a temporary add-on) exactly which folder or registry key the
owner's Zen reads native messaging host manifests from; clean up everything. Report both before going on.

== Step 2: stage 5, the browser extension 1.0.0 (PLAN.md 4.7, stage 5) ==
1. Arcade-browser (PLAN.md 4.7 is the spec; this is the full list. Most is built, see "Stage 5 so far": check each
   item against the code and its tests, and build what's missing):
   Base: one TypeScript codebase, no framework, two builds: Chromium-family MV3 (Chrome, Edge, Brave, Vivaldi; the
   helper writes no host file for Opera;
   service worker; a fixed `key` so the extension ID is the same wherever it is unpacked) and Firefox-family MV3
   (Firefox, Zen and other forks; background script). The design kit's tokens from Arcade-Link, light and dark.
   The extension knows NO app's actions: every item it shows is an offer the Arcade helper returns over native
   messaging (`dev.arcade.helper`) for what the user is pointing at, using the user's pins/hides/defaults and the
   catalog rules. A new app or action appears without an extension update.
   Surfaces:
   a. Right-click menus on: an image, a link, a video or audio element, selected text, the page itself, and a PDF.
      Grouped as the offers say ("Arcade ▸ Convert ▸ ..."), pinned/default actions first, "More..." opens the popup.
   b. On-page buttons:
      - Under every YouTube video: a Download button with the full form from Box's downloader card (video/audio,
        quality, format, subtitles), remembering the last choice; plus Transcript, Thumbnail and Audio only as
        offers. The same button on the other sites Box's downloader supports, where the page has a video element.
      - On images: a small hover button (a setting, on by default) with the image offers.
      - Where buttons go on each site (CSS selectors) is data in catalog.json `browser.sites`, never code, so a
        site layout change is fixed in the catalog without an extension release (MV3 forbids remote code; selector
        data is allowed).
   c. Toolbar popup = the Island in the browser: search every action of every installed app, including actions
      with no input (calculator, units, currency, time zones, dates, colour, password, UUID, QR for this page's URL,
      IP, WHOIS for this site, site check, ...); each action's options form is drawn from its card's data; recent
      jobs with live progress, cancel, and open/reveal the result.
   d. Live results on selected text: when the selection looks like an amount, quantity, time or date, the menu
      title shows the answer from Box's converters ("12 USD ≈ ₹1,002", "5 mi = 8.05 km") within 150 ms, otherwise
      a plain entry.
   e. Finished downloads: a notification "Downloaded report.pdf · Compress · OCR · Open in Look" from the offers
      for that file (a setting, on by default).
   f. Send to my devices: on links, images, selections and the page URL, listing the user's devices from Clipboard
      (`clipboard.devices`), greyed out with the reason past Clipboard's limits (16 MB, 32 files).
   g. Not connected: "Install Arcade Tools to connect" with a link; an app that isn't installed shows
      "Install Arcade X" (Tools' request_install).
   h. Settings page: hover button on/off, download notifications on/off, connection status and a "Test connection"
      (done in #4, with the keyboard help).
   What the user must find there, per app (PLAN.md 4.8; it comes from the cards, check every line in the e2e):
   - Box: media download (video, audio, formats, subtitles), transcript, thumbnail, all images on the page, direct
     file download, page to PDF or screenshot, page to text/Markdown, site check, WHOIS, QR for the page; every image
     tool on any web image (fetched to a handoff file first: convert, resize, compress, crop, remove background,
     upscale, palette, ...); text tools on selections (clean, case, statistics, diff, JSON format, JWT, regex, hash,
     encode/decode, URL inspect, text to speech, QR); the live converters; the no-input tools and saved pipelines
     in the popup; screen tools listed as "Open in Box".
   - Lens: Read text, Scan QR/barcode, Pick colours, Find links/emails/phone numbers/dates/addresses and its other
     recognizers and chains on web images; Pin on screen.
   - Look: Preview a link or a downloaded file; Inspect.
   - Find: "Search my files for this" on selected text.
   - Shelf: "Keep on Shelf" for links, images, text and the page.
   - Clipboard: "Copy to Arcade Clipboard" and "Send to my devices ▸ <device>".
   - Wheel: "Add to Wheel" on any offer.
   - Tools: "Install Arcade X", engine hints ("Install FFmpeg").
   Tests (PLAN.md section 5.6), all in CI on every PR, each written to fail first:
   - Chromium: Playwright with the unpacked extension (headed under Xvfb), the real helper and real app packages;
     menus through the extension's own handlers (Playwright can't click browser menus); the YouTube button against a
     local YouTube-like page (CI gets "confirm you're not a bot" from real YouTube); downloads from a local server;
     the 150 ms live-result budget measured.
   - Firefox: the add-on installed as temporary through Firefox's own WebDriver BiDi (what the repo does; Selenium
     and geckodriver aren't needed), the same scenarios.
   - Native messaging end to end through the real host files the helper writes, for both families.
   Distribution: the release workflow attaches Arcade-browser-chromium-<v>.zip and Arcade-browser-firefox-<v>.xpi,
   signed (unlisted) with `web-ext sign` using the AMO_JWT_ISSUER / AMO_JWT_SECRET secrets from step 1; rc → test
   → stable like the apps.
   Installing it (the owner's requirement: Tools does ~90% of the work, for Chromium- AND Firefox-family browsers,
   and the docs make the rest obvious). Browsers never let an app install an extension silently, so the aim is
   one click or one confirmation per browser. What browsers allow (checked 2026-11-24 against Chrome's
   developer.chrome.com "Use alternative installation methods" and Mozilla's add-ons blog; verify each on this
   computer before relying on it):
   - Chromium family. Windows and macOS accept an app-registered extension only from the Chrome Web Store: a
     registry entry (Windows, `update_url`; the docs name HKLM\Software\[Wow6432Node\]Google\Chrome\Extensions\<id>)
     or a per-user `External Extensions/<id>.json` with `external_update_url` (macOS); the browser then asks the
     user to enable it at its next start (one click). Linux reads only root-owned folders (/opt/google/chrome/
     extensions, /usr/share/google-chrome/extensions), which an AppImage can't write. So: ASK THE OWNER whether to
     publish on the Chrome Web Store (a one-time $5 developer account; "unlisted" is fine). With it: Tools writes
     the registry/JSON entry where it can (the Windows installer runs elevated) and otherwise opens the store page
     in that browser ("Add to Chrome", one click), and the store keeps it updated. Without it: Tools unpacks the
     release zip to a fixed folder, opens that browser's extensions page, copies the folder path, and shows the
     three steps (Developer mode → Load unpacked → paste) with pictures; this is the fallback either way. Check
     Edge (its own store, or "Allow extensions from other stores"), Brave, Vivaldi, Opera on this computer.
   - Firefox family (Firefox, Zen, LibreWolf…). Sideloading from extension folders ended in Firefox 74 (ESR and
     enterprise policies still allow it), so: the signed unlisted .xpi from the release, opened by Tools in that
     browser from a local file (`firefox /path/arcade.xpi`; a local file avoids the "prevented this site from
     installing an unverified add-on" block) → Firefox's "Add Arcade?" → one click. Self-distributed add-ons only
     update through `browser_specific_settings.gecko.update_url` → an updates.json you host (e.g. on the release
     or GitHub Pages): add it, or the owner gets stuck on the first version. A listed AMO page is the other option;
     ask the owner.
   - Tools' Everywhere page: one row per browser the helper found, with "Add to <browser>" doing the above and a
     live status: "Not added" → "Waiting for you in <browser>" → "Connected ✓" once the extension pings the helper
     (needs a ping the helper records; the popup shows connection today). "Test connection" on the extension's
     settings page uses the same ping.
   - Docs: Tools' docs/user/everywhere.md and Arcade-browser's user page: per browser family, what Tools does and
     the one click left for the user, with screenshots taken on this computer; plus the manual fallback.
   - Tests: e2e that the Everywhere page's buttons write the right entry/open the right file (no real store in
     CI), and that "Connected" appears after the extension's ping.
2. Arcade-catalog: `browser.sites` for YouTube and the downloader's other sites (PR #22; add sites once checked on
   the real pages, e.g. the downloader's other supported sites).
3. Arcade-Link: the helper writes host files to both Zen candidates (crates/arcade-helper/src/integrations/
   browsers.rs). If step 1 B finds Zen reads a third place, add it (Link 1.1.3 after its CI and real-fleet e2e);
   if it reads one of the two, remove the other in the same way. Then Tools ships the newest Link (the next Tools,
   1.1.4, through the release flow), and Arcade-browser's test/e2e/apps.json moves to that Tools release. If Zen reads
   one of the two and nothing changes, Tools 1.1.3 (Link 1.1.2) already has everything.
4. Release the extension 1.0.0 after its CI, the e2e with the released helper and Box, and a check that the .xpi is
   signed.

== Step 3: the rest of stage 7 ==
- Tools' docs/user/everywhere.md: the browser section (install steps for Chrome/Edge/Brave and Firefox/Zen, with
  pictures) and "Connected" check; user pages for the extension in Arcade-browser.
- Each app README: change "the browser extension will offer ... when it ships" to say where it is now.
- catalog.json: the extension entry if the catalog lists it, `pairs` sentences where an app has none (Box,
  Clipboard, Look, Shelf, Wheel fall back to Link's compiled sentences today), and `rules` (hide/rename/boost/jobs)
  for anything the real-user run shows is noisy.
- Arcade-catalog draft PR #9 (the owner's October report): ask the owner whether to merge or close it.

== Step 4: stage 8, real-user runs and fixes ==
Linux first (a real desktop with Chromium, Firefox and Zen, Nautilus and Dolphin): Tools updated to its latest
version through its updater, the other apps as the owner updated them from Tools (ask the owner to update any app
that's behind; don't do it yourself), set up the extension, then use every surface of PLAN.md 4.5 and 4.7 on real files and real
sites and every app's offers. For each problem: a test that fails first, the fix, re-release the affected app.
Then LOCAL-PROMPTS.md prompt C (Windows) and prompt D (macOS) on the owner's PCs, with two additions to both:
- Arcade Lens pin menu (RD-LENS-4, fixed in Lens 1.1.0 but never seen on a real desktop): select a small screen
  area, pin it, right-click the pin: the whole menu must be visible, not cut off by the pin's window; after the menu
  closes the pin returns to its size. Screenshot both.
- macOS only: Finder → right-click files → Quick Actions shows "Arcade…" and each pinned action (Tools 1.1.1), they
  run, and they disappear after "Uninstall everything".
Write dev/everywhere/REAL-USER-RUN.md (Linux) and the C/D reports; supersede dev/v1/HANDOFF.md with
dev/everywhere/HANDOFF.md.

== Still open from the cloud session (do these too) ==
- Find 1.1.0 was released from v1.1.0-rc.3 WITHOUT three of its gates (the owner's decision on 2026-11-23): the
  macOS dmg smoke never got a GitHub Mac (twice), and the Tier 1/Tier 2 Linux desktop gates, which wait on it, were
  skipped. When macOS runners are available again, run Find's gates.yml on the v1.1.0-rc.3 tag (input previous:
  v1.0.1) once and record the result in Arcade-Find docs/v1/PROGRESS.md; anything that fails gets a test, a fix
  and a 1.1.1. If Find's docs PR for 1.1.0 (CHANGELOG dated, PROGRESS, STATUS) isn't merged, merge it.
- Arcade-Link CI: jurplel/install-qt-action has no timeout in ci.yml and e2e.yml (3 places); cap it at 10 minutes
  with one retry step, as Arcade-Shelf's ci.yml does (a hung Qt download held a job for 1h46m).
- Look: the Tauri 2.12 upgrade with the plugin updates Dependabot proposed (adds second copies of cssparser,
  html5ever, dom_query: check binary size), notify-rust 4.19 and zip 9.8 when the toolchain moves to Rust 1.89.
  Playwright stays on 1.64.1 until the Chromium abort "Check failed: has_site_" in the sandboxed HTML preview check
  is gone; check Look's HTML preview on Windows (WebView2 is Chromium) when WebView2 reaches that Chromium.
- Clipboard: hotkey_manager 0.4 and window_manager 0.7 with the move to Flutter 3.50 (Dart 3.14).
- Clipboard CI: the Android job has no Gradle cache, so every run fetches the Kotlin/Gradle plugins from Maven
  Central; the v1.1.0-rc.2 Release run failed once on "Received status code 429 ... Too Many Requests". Add a Gradle
  cache that is saved only on main (Link spec section 4), e.g. gradle/actions/setup-gradle with
  `cache-read-only: ${{ github.ref != 'refs/heads/main' }}`.
- Find: accesskit_unix 0.24, smithay-client-toolkit 0.20 and x11rb 0.14 only together with an egui/winit update.
- Find start-up stall (open, cause unknown): the v1.1.0-rc.1 and rc.2 Release runs each failed one end-to-end check
  with a Find resident that never answered --status and printed nothing (rc.1 tests/real-peers.py, where Look and
  Box didn't register either; rc.2 tests/wayland-lifecycle.py). Every PR/main run passed, including 20 repeats.
  Since #35 real-peers leaves target/e2e/real-peers/failure-diagnostics.json and logs/; since #36 the resident writes
  start-up milestones to events.log (starting, lock taken, service started, answering commands), which both tests
  keep. If it happens again, read those in the e2e-screenshots artifact and fix the step where it stopped. The earlier one-off "0.4.3 did not load the configured pins and
  history" (check-upgrade.py, 0 of 20 repeats) may be the same stall: check-upgrade now prints the app's state too.
- Box: gates back to `--dashboard` once Link's runner supports it there; a real-fleet e2e of the helper with Box.
- Lens: LN-10 (the colour-pick loupe label shows the dimmed overlay colour).
- Stage 9 (only when the owner has certificates): signed Windows sparse package with IExplorerCommand, signed
  installers; macOS Developer ID signing, notarization and a Finder extension.

Begin by checking the state (the releases above), then update Tools through its updater, then work through
everything that's left in the order you judge best. Before each step, tell the owner in two or three plain
sentences what you are about to do. Prompts C and D run on the owner's other PCs: ask the owner there before
installing or updating any app, for the same reason (they may want to watch the delta updates).
```
