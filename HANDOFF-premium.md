# Arcade premium plan: handoff (2026-12-15)

Working state for the next session (cloud). It is not user documentation. The plan itself is the owner's Claude Doc
"Arcade suite: 10x premium plan". About 85% is done: all code that needed the owner's Windows PC is written,
pushed and live-tested there. What's left is Linux testing, three small code items, CI, and Phase 3 (Link 1.4.0
tag, re-pin, releases).

## Owner's rules (unchanged, all mandatory)
- Nothing may break. The owner tests on Windows and Linux (CachyOS + Hyprland); macOS must not regress. Every app keeps
  working alone; new behaviour degrades to today's when a peer app is missing or Link is off.
- Memory: all Arcade apps together stay around or under 700-800 MB. Warm surfaces are bounded.
- Hyprland only via runtime `hyprctl keyword` (never the user's config).
- **Never merge red CI.** Commit as "qa p1" (`git -c user.name="qa p1" -c user.email="$(git log -1 --format=%ae)"
  commit`); **no AI attribution anywhere**: no Co-Authored-By, no "Generated with" in PR bodies (each repo's
  CLAUDE.md). Pass explicit merge messages. Apps merge with `merge`; Link and catalog squash. No HTML tracker pages.
- Shortcut requirements for every app: the recorder accepts any valid chord; conflicts with other Arcade apps and the
  system are shown with **Take it from <App>**; shortcuts work after a restart and after a settings change; closing
  the window keeps the app in the tray, quitting is from the tray. A cleared shortcut is an empty accelerator in the
  manifest (SPEC 8.5).

## Where every repo stands (all pushed; nothing exists only on the PC)

| Repo | Branch | Head | PR | CI at head | Windows live test |
|---|---|---|---|---|---|
| Arcade-Link | premium/link-1.4 | 1389534 | #106 (draft) | green | n/a |
| Arcade-clipboard | premium/picker | b8cb4d6 | #55 | **green (11/11)** | passed |
| Arcade-look | premium/look-1.2-more | 8117a36 | #64 | running (see below) | passed |
| Arcade-tools | premium/tools-10x | 3887d39 | #93 | red: LINK-2 only; macOS cancelled (no runner) | passed |
| Arcade-control | premium/control-1.1-more | 8b7ec2f | #23 | red: LINK-2 only | passed (bug found and fixed) |
| Arcade-lens | premium/lens-1.3 | 6d79f49 | #60 | green except macOS (re-run started) | passed |
| Arcade-wheel | premium/ring-surfaces-motion | 6dcb328 | #36 | red: Linux AppImage "vendored differs from released source" only | unit tests only |
| Arcade-Shelf | premium/tiles-motion | c038fac | #33 | macOS re-run started (hdiutil retry added) | not this session |
| Arcade-Find | premium/find-fallbacks-motion | a9e2e1f | #47 | green | used as the peer in every Take it from test |
| Arcade-box | premium/box-1.3 | 2bfe793 | #84 | green | not this session |
| Arcade-catalog | premium/install-contract | (see PR) | #31 | check it | n/a |

Rust apps pin Link at `rev = "31a6718df2bb62515ae2562659d3d698c4a19ab9"` (Box still at a62c4a1). Look's pin also
carries `version = "1.4.0"` because cargo deny rejects wildcards.

**macOS CI:** every cancelled macOS job this week was GitHub, not code: "The job was not acquired by Runner of type
hosted even after multiple attempts. Due to capacity constraints, jobs targeting macOS arm64 runners may experience
longer queue times." Re-run them (`gh run rerun <run> --job <job>`); never merge until they are green.

**LINK-2 / vendored failures** (Tools, Control, Wheel) clear only in Phase 3: LINK-2 wants a v1 tag pin, Wheel's
check wants the vendored Link to match a released tag.

## Done on 2026-12-14/15 (Windows PC)
- Clipboard: "No clips" in the picker fixed; picker opens at its own size from a minimized window (native
  `unminimize` bridge); Show closes the picker first; recorder with conflicts and Take it from; Linux CI flake fixed.
- Tools: tour, What's new, Print sheet, Mica, macOS shortcut family, cheat sheet hint uses the chosen key, printed key
  names ("Ctrl+Alt+/" not "Slash", arrows), a cleared Arcade shortcut stays listed as "No shortcut" and can be set
  again, Linux closed window frees memory after 8 s.
- Look: recorder mock and UI checks on Windows paths; **`shortcut.used` now sent for real and listed in the manifest
  (8117a36)**; the Linux `link_consumer` peer test now counts `ids::APPS.len() - 1` (Link 1.4 added Control, so 7
  peers, not 6) — that test was the red "Check (ubuntu-24.04)"; confirm it is green.
- Control: **Settings now rewrites the manifest when a shortcut changes** (before, only Tools' path or a restart did,
  so other apps saw the old key); a cleared shortcut stays in the manifest with an empty accelerator.
- Lens: history keeps a month (at most 500, pruned on save); What's new card on General after an update (marker file
  `whats-new-seen` in the config dir, new installs skip it).
- Wheel: tests fixed for Windows and macOS. Shelf: hdiutil attach retries.
- Catalog: PR #31 validates the `install` object exactly as Tools' `AppContract::from_catalog` reads it (validator,
  schema `$defs/installContract`, CONTRIBUTING section, tests).

Windows live tests passed for Clipboard, Look, Tools, Lens and Control: recorder, conflict text ("Arcade Find already
uses Ctrl+Alt+F."), Take it from Find (manifests updated on both sides), cleared shortcuts, restart keeps the key,
close-to-tray with the shortcut still working. Tools' cheat sheet opens on Ctrl+Alt+/ with the window closed.

## What's left (do it in this order)

### 1. Small code items
- **Find: send `shortcut.used`** when Find's own global shortcut fires (Find has none today). Pattern: Look
  `src-tauri/src/link.rs` `shortcut_used` (Presence `publish_event(arcade_link::manifest::events::SHORTCUT_USED,
  {"text": <shortcut id>})` off the UI thread) and list `EventInfo::shortcut_used("Arcade Find")` in the manifest's
  `events`. Control and Lens already do it. Also from the old plan: replace Find's local FirstFrames and overlay
  constants with Link's.
- **Wheel: confirm `shortcut.used`** is published on trigger (grep shows files mention it; verify it is real, not a
  stub, once the vendored Qt module is at v1.4.0).
- **Look**: confirm PR #64 CI is green at 8117a36 (Linux `link_consumer` test).

### 2. Linux testing (owner requirement; nothing was live-tested on Linux yet)
Control's full test suite passed on Linux (WSL) at 8b7ec2f. Everything else is still to do. For every app, on Linux:
build, run the test suite, then run it under a Wayland compositor (sway headless + grim for screenshots works:
`WLR_BACKENDS=headless WLR_LIBINPUT_NO_DEVICES=1 sway`, `grim out.png`, `wtype` for keys) and check: Settings
opens, the recorder records a chord, the conflict text and Take it from <App> appear and work (both manifests in
`~/.local/share/arcade/apps/` or the Link registry update), a cleared shortcut shows "No shortcut", the key survives a
restart, closing keeps the app in the tray. Save screenshots and list them in the final report.
Report explicitly the **Hyprland-only paths that were not exercised** (no Hyprland available outside the owner's
machine; CI's `desktop / hyprland` job covers part): registering via `hyprctl keyword bind`, rebinding at runtime
after a change, Take it from unbinding the peer via hyprctl, the single Hyprland open animation and layer/window
rules.

### 3. CI, app by app
Re-run cancelled macOS jobs until a runner takes them. Never merge red.

### 4. Phase 3: release (check every app against the owner's plan doc first)
1. Link 1.4.0: un-draft and squash PR #106 (green at 1389534), then tag.yml rc -> Release -> Gates -> Promote.
2. Each app: swap the pin for `tag = "v1.4.0"` (Rust; keep `version = "1.4.0"` where cargo deny needs it),
   `cargo update -p arcade-link`, sync-design; re-vendor at v1.4.0 for Shelf and Wheel (Wheel's
   `scripts/revendor` / Shelf `scripts/vendor-link.py`). This clears LINK-2 (Tools, Control) and Wheel's vendored check.
3. Release each app with tag.yml rc -> Release -> Gates -> Promote; merge apps with `merge`, Link and catalog squash,
   explicit messages, no attribution. Catalog PR #31 squash after its CI is green.
4. Final report to the owner: per app what changed, CI state, Windows evidence (above), Linux evidence (screenshots),
   and the Hyprland-only list.

## Notes
- The owner's PC is back on the installed apps (all manifests point at `%LOCALAPPDATA%\Programs\...`, keys: Box
  Ctrl+Alt+Space, Clipboard Ctrl+Alt+V, Control Ctrl+Alt+U / Ctrl+Alt+P, Find Ctrl+Alt+F, Lens Ctrl+Alt+Shift+L,
  Look Ctrl+Alt+Shift+Space, Shelf Ctrl+Alt+S, Wheel F8). Nothing else needs the PC.
- Windows-only Flutter widget-test failures in Clipboard (startup notice CB-8, create mesh) also fail on base
  88a8a3b; not caused by this work.

## Local build notes
- Qt apps (Wheel, Shelf): Qt 6.8; on a conda-style Qt prefix pass `-DPKG_CONFIG_USE_CMAKE_PREFIX_PATH=OFF`; Wheel
  without layer-shell-qt needs `-DARCADE_REQUIRE_LAYERSHELLQT=OFF` (dev only). Each repo's `scripts/check` runs
  what CI runs (Look's Linux part needs an Arcade-Link checkout next to it for `tools/e2e.py`).
- Wheel test targets: `test_WheelController`, `test_WheelLink` (`ctest -R`).
- clang-format 18 misformats a whole test file when a test function holds `#ifdef`: use a runtime check instead.
- A Tools dev build needs `cargo build --release -p arcade-tools-overlay` next to the main exe, or the cheat-sheet
  shortcut doesn't register.
