# Arcade everywhere: handoff (2026-11-29, from the owner's computer back to the cloud)

Supersedes `dev/v1/HANDOFF.md`. The plan is `dev/everywhere/PLAN.md`; the local prompts (A–D) are in
`LOCAL-PROMPTS.md`. The rules of the takeover prompt still hold: commits as `Claude <noreply@anthropic.com>`, no
footers; branch + PR, never push to main; merge only on all-green heads (apps: `--merge --match-head-commit
$(git rev-parse HEAD)`, Link/catalog: squash); one re-run only for infrastructure failures; at most 3 app repos in
flight; releases rc (tag.yml) → Release → Gates → Promote → byte check → docs PR. **The owner updates every app on
their computers through Tools; never download, install or update an app for them.** Do the byte check with GitHub's
asset digests (`gh api repos/qa-p1/<repo>/releases/tags/<tag> -q '.assets[]|"\(.name) \(.digest)"'`), not by
downloading. Usage is limited: work in few, direct steps.

## Done in this session

- Step 1: 11 merged `wip-*` branches deleted (and Look's `wip-restart`, owner's choice); the "update to 1.0.0" note on
  Lens v0.4.1 and v0.4.2; Arcade-browser Dependabot alerts on; **AMO_JWT_ISSUER and AMO_JWT_SECRET set** on
  Arcade-browser; catalog PR #9 merged (owner's choice).
- Zen (prompt B): Zen 1.23.4b reads native messaging hosts only from `~/.mozilla/native-messaging-hosts`, also with
  profiles in `~/.config/zen`; same for XDG-profile Firefox. Fixed in **Link v1.1.3** (tagged; #94 #95 #96), which
  also adds `live` card actions and the helper's `answer`, `devices`, `ping`, offers' `effects`, `status
  browserList`, and the Qt download cap in CI.
- **Box 1.0.3 released** (Island no longer shrinks on Hyprland; re-fitted on reopen; #69 #70). Byte check passed.
  Docs + version 1.0.4 are PR #72.
- Box #71 merged (for 1.0.4): `box.answer` quick answers (Link live) and the downloader's "Download audio only (MP3)".
- **Tools #74 merged** (1.1.4): Everywhere → Browsers with Add to <browser> (Chromium: unpack + local setup page,
  since Chromium 156 ignores `chrome://extensions` from the command line; Firefox family: open the signed .xpi),
  Connected from the ping, Link 1.1.3. `v1.1.4-rc.1` tagged; Release run 46247453278 was running.
- Find 1.1.0's skipped gates ran once on v1.1.0-rc.3 and all passed (#42). Clipboard: Gradle cache (#47).
- Catalog #26: `pairs` for Box, Clipboard, Look, Shelf, Wheel.

## Done after the handoff (cloud, 2026-11-29)

Items 1–5 of the earlier "Next" list are done:

- **Tools 1.1.4** released and byte-checked (Release 46247453278, Gates 46249964537 with `update-from` an rc,
  Promote 46252119714); docs #81. tray-resident-e2e did not fail again.
- **Box 1.0.4** released and byte-checked (Release 46250981022, Gates 46255350012 13/13, Promote 46255992410); docs #73.
- **Extension 1.0.0** released: Arcade-browser #5 (Tools 1.1.4 and Box 1.0.4 in the e2e; Box's video/audio entries may
  be disabled with a yt-dlp reason on CI), #6 (an rc tag on the release's version), #7 (the release runs from main
  for any tag, prints the Mozilla keys' lengths, never publishes a stable release without a signed add-on; README
  "Releases" says how to set the keys from a file). `v1.0.0` has the Mozilla-signed `.xpi` (unlisted), `updates.json`,
  the Chromium zip, the source zip and SHA256SUMS.
- **Firefox add-on stays unlisted (owner's choice):** Mozilla signs unlisted versions automatically within minutes;
  a listing waits for review. #8 tried the listing and #9 reverted it (keeping #8's e2e fix: point at a picture or
  video until its button shows). Nothing was sent to the listed channel; the version on main is 1.0.0. A
  `v1.0.1-rc.1` prerelease was made from #8 before the revert; unless the owner deleted it, the next 1.0.1 rc is
  `v1.0.1-rc.2`. No Chrome Web Store for now (owner's choice): Chromium browsers load it unpacked.
- **Install docs:** Tools' everywhere.md has per-browser steps (Firefox family: Tools or the .xpi; Chromium family:
  Tools plus Load unpacked, by hand from the zip, updating), #82. The "browser extension … when it ships" sentence is
  gone from Lens #46, Look #52, Clipboard #49 and Wheel #33, which now link to those steps (Box, Find and Shelf had
  no such sentence).
- **Clipboard #48** merged (the release-signed APK as an artifact). The owner's 3uTools signing of the IPA failed
  with Apple's -80046 (Apple refusing the sign-in token), not a problem in the IPA.
- **Look 1.1.2** released and byte-checked: Rust 1.92 (#49), Tauri 2.12 with notify-rust 4.19 and zip 9.9 (#50,
  installers up to 1.7% larger), version (#51); Release 46265253598, Gates 46268528119 12/12, Promote 46269281836;
  docs #52.

## Next, in order

1. Clipboard hotkey_manager 0.4/window_manager 0.7 with Flutter 3.50.
2. Find's accesskit/sctk/x11rb with an egui update.
3. Box gates back to `--dashboard`.
4. Link 1.1 helper real-fleet e2e with Box.
5. Stage 9 when the owner has certificates.

## Needs the owner's computer (ask them; do these last)

- **Stage 8 real-user run on their Linux PC** (Hyprland, Chromium, Firefox-less XDG profile, Zen 1.23.4b, Nautilus,
  Dolphin), after Tools 1.1.4, Box 1.0.4 and the extension are out and the owner has updated the apps from Tools:
  Add to Chromium/Zen from Tools, every surface of PLAN 4.5/4.7, real YouTube (the catalog's YouTube anchors matched
  on 2026-11-29; Vimeo showed a bot check to a headless browser, so check Vimeo's anchors there), Clipboard pairing
  and Send to my devices, Lens LN-10 (colour-pick loupe; likely a capture taken while an earlier overlay showed),
  the screenshots for Tools' everywhere.md and Arcade-browser's docs/user. Write `dev/everywhere/REAL-USER-RUN.md`.
- Prompts C (Windows) and D (macOS) with the Lens pin-menu and Finder Quick Actions additions; ask before any
  install on those PCs.
