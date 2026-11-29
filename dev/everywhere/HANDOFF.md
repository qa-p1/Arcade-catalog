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

## Next, in order

1. **Tools 1.1.4:** when Release 46247453278 is green, Gates on `v1.1.4-rc.1` (previous `v1.1.3`, `update-from` an
   earlier rc prerelease), Promote, digest byte check, docs PR (CHANGELOG dated, STATUS, PROGRESS with run links).
   tray-resident-e2e failed once on CI (two `--background` residents after the window closed; 3/3 local passes); its
   assertion now prints each process's argv, parent and Tools' log. If it repeats, fix the cause it names.
2. **Box 1.0.4:** merge #72 when green, tag `v1.0.4-rc.1`, Release, Gates (previous `v1.0.3`), Promote, byte check,
   docs PR.
3. **Extension 1.0.0** (branch `claude/extension-1.0.0`, pushed, no PR yet): set `test/e2e/apps.json` to Tools
   1.1.4 and Box 1.0.4 (tag, asset, sha256 from SHA256SUMS), open the PR. Its new e2e covers live answers (150 ms),
   the ping → `status browserList` Connected, and Box's video/audio entries incl. `#audio`. Merge when green, then
   `tag.yml` `v1.0.0-rc.1` → check the prerelease → `tag.yml` `v1.0.0` on the same commit (Mozilla signs it; check
   the release has a signed `.xpi` and `updates.json`). Then a docs PR updating each app README's "browser extension
   comes later" sentence (Box, Lens, Look, Find, Shelf, Clipboard, Wheel).
4. **Clipboard #48** (keep the release-signed APK as an artifact): merge when green. The owner asked for phone
   builds: iPhone IPA run 46247955644 (unsigned; owner signs), APK from #48's run.
5. **Look:** Tauri 2.12 and the plugin updates need Rust ≥1.92 (every 2.12 release; Look is pinned to 1.88 and on
   the newest versions 1.88 allows). Move Look's toolchain to 1.92 (fix new clippy lints), then the upgrade with
   notify-rust 4.19 and zip 9.8, binary size check, release 1.1.2.
6. Still open from the takeover prompt: Clipboard hotkey_manager 0.4/window_manager 0.7 with Flutter 3.50; Find's
   accesskit/sctk/x11rb with an egui update; Box gates back to `--dashboard`; Link 1.1 helper real-fleet e2e with
   Box; stage 9 when the owner has certificates.

## Needs the owner's computer (ask them; do these last)

- **Stage 8 real-user run on their Linux PC** (Hyprland, Chromium, Firefox-less XDG profile, Zen 1.23.4b, Nautilus,
  Dolphin), after Tools 1.1.4, Box 1.0.4 and the extension are out and the owner has updated the apps from Tools:
  Add to Chromium/Zen from Tools, every surface of PLAN 4.5/4.7, real YouTube (the catalog's YouTube anchors matched
  on 2026-11-29; Vimeo showed a bot check to a headless browser, so check Vimeo's anchors there), Clipboard pairing
  and Send to my devices, Lens LN-10 (colour-pick loupe; likely a capture taken while an earlier overlay showed),
  the screenshots for Tools' everywhere.md and Arcade-browser's docs/user. Write `dev/everywhere/REAL-USER-RUN.md`.
- Prompts C (Windows) and D (macOS) with the Lens pin-menu and Finder Quick Actions additions; ask before any
  install on those PCs.
