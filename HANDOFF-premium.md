# Arcade premium plan: handoff (2026-12-13)

This is working state for the next session. It is not user documentation. The plan itself is the owner's Claude Doc
"Arcade suite: 10x premium plan".

## Owner's rules
- Nothing may break. The owner tests on Windows and Linux (CachyOS + Hyprland); macOS must not regress. Every app keeps
  working alone; new behaviour degrades to today's when a peer app is missing or Link is off.
- Memory: all Arcade apps together stay around or under 700-800 MB (less is better). Warm surfaces are bounded: a
  resident app keeps its overlay hidden; an on-demand app keeps a 60 s grace and then exits.
- Order: finish the code for every app, then CI app by app, then check every app against the plan, then release
  stables one at a time (tag.yml rc -> Release -> Gates -> Promote). Link 1.4.0 goes first, so apps can bump their pin.
  No multi-week roadmap.
- Integration: one verb per app, delegation through Arcade Link, no central runtime, Hyprland only via runtime
  hyprctl keyword (never the user's config).
- Never merge red CI. Commit as "qa p1"; no AI attribution anywhere (see each repo's CLAUDE.md). Pass explicit
  merge messages. Apps merge with `merge`; Link and catalog squash. No HTML tracker pages.

## Branches
Continue on each repo's working branch (it has the PR). `wip/premium-handoff` in every repo points at the same commit
as its working branch. CI states are at the listed head.

| Repo | Working branch | Head | PR | CI at head | Phase 1 code |
|---|---|---|---|---|---|
| Arcade-Link | premium/link-1.4 | a62c4a1 | #106 | green | done |
| Arcade-Find | premium/find-fallbacks-motion | 06021bc | #47 | red: check (macos-15) only | done |
| Arcade-box | premium/box-1.3 | 942860a | #84 | red: Check on all four OSes (not looked at yet) | done |
| Arcade-clipboard | premium/picker | 88a8a3b | #55 | green | done |
| Arcade-look | premium/look-1.2-more | 448158d | #64 (draft) | red: Installers / Linux (expected: regenerate packaging/linux/native from the artifact), Check windows and macos | done |
| Arcade-wheel | premium/ring-surfaces-motion | 9f480eb | #36 | green | done (shortcut.used waits for the Link 1.4 Qt module) |
| Arcade-Shelf | premium/tiles-motion | 34261d1 | #33 | running at handoff | done |
| Arcade-control | premium/control-1.1-more | 6ef1a96 | none yet | not run | NOT DONE |
| Arcade-tools | premium/tools-10x | 026c3c6 | #93 | red: 8 checks (appimage, dmg, ...) | NOT DONE |
| Arcade-lens | premium/lens-1.3 | 11300d6 | #60 | red: test on 3 OSes (WIP doesn't build) | NOT DONE |
| Arcade-catalog | premium/install-contract (to create) | - | none | - | NOT DONE |

Apps that use Link 1.4 before it is tagged pin the PR commit: Rust `rev = "a62c4a1fe9356e44ba8bbd88781e1e318781b5e8"`;
Shelf vendors the Qt module and kit from that commit (scripts/vendor-link.py). Phase 3 swaps every pin for `v1.4.0`.

## Done this session (2026-12-13)
- **Box**: live provider "Tools" (search.query/search.run), shortcut.used, Island PERF-3 (status and --status),
  result card for single-output jobs (Open, Copy, Pin, Send to Shelf, Open in Look, Show in folder, More; no Undo:
  there is no safe trash), Troubleshooting tray with About, macOS default Shift+Super+Space for new installs,
  What's new card, Windows 11 Mica on the Dashboard (opt-in setting, Windows 11 only).
- **Find**: provider not_found read from the reason too, What's new card.
- **Clipboard**: live provider "Clips" wired into the Link handler, not_found errors, Troubleshooting tray on Linux
  (DBusMenu), Windows and macOS, About opens Settings there, macOS Alt+Super+V for new installs (and a fix: a fresh
  profile saved the previous default on its second launch), What's new card; notices/CI accept a rev pin.
- **Look**: AppImage 165 -> 107 MiB (decoder-only FFmpeg built in CI, unused GStreamer plugins dropped, 120 MiB CI
  gate), look.inspect thumbnail option, macOS Alt+Super+Y, Troubleshooting tray, What's new card. Draft PR #64.
- **Wheel**: slot suggestions (Control's snapshot blended with the picker's own frecency, deck apps left out),
  PERF-3, Troubleshooting tray with About, overlay text 14 px (tested), welcome and What's new cards, light/dark
  petal shots in docs/user/images.
- **Shelf**: vendored Link 1.4 Qt module and kit; live provider "Shelf" (every collection, Open/Copy/Remove,
  not_found); aliases (item menu, Alias...) and usage ranking in the filter and search, clearable in Settings >
  Storage; shelf.add carries job `item.keep` (Send to Shelf target); PERF-3; shortcut.used; Troubleshooting tray with
  About; overlay type 15/14 px in the panel; macOS Alt+Super+S for new installs; welcome (empty collection) and
  What's new (Settings); UI test frame wait asks for a frame on every poll (the macOS UiTest failure).

## What's left
### Phase 1 (code)
- **Control**: real app icons per platform (icon theme on Linux, shortcut icons on Windows, bundle icons on macOS,
  letter tiles as fallback), UI wiring of the core in c3d392e, snapshot writer (`<registry>/../search/arcade.control.json`,
  items kind "app", score 0-100, mergeKey "app:<desktop id | bundle id | install key>") and search.run on its Link
  server, shared items, a PR. Check the WIP 6ef1a96 builds first.
- **Tools**: appimage and dmg checks (red), tour UI, printable shortcut sheet, warm window under 200 ms,
  Troubleshooting tray, rollback, Mica, docs. verify-vendored.py may need rev support.
- **Lens**: make the WIP build, platform drag-out (leave it out where egui/winit can't), a month of capture history
  (at most 500, clearable), shared items.
- **Catalog**: branch premium/install-contract: document and validate the `install` object as Tools reads it.
- Shared items to recheck on every app: PERF-3, Troubleshooting tray, shortcut.used, welcome + What's new, macOS
  Option+Command family (new installs only), overlay text >= 14 px, Hyprland single animation.
### Phase 2 (CI, app by app; never merge red)
Box, Find (macOS), Look, Tools, Lens are red; Shelf was running. Look's Linux installer job prints the regenerated
packaging/linux/native: commit it from the artifact.
### Phase 3 (check against the plan, then release one at a time)
1. Link 1.4.0: squash PR #106, tag.yml rc -> Release -> Gates -> Promote.
2. Each app: swap the pin for `tag = "v1.4.0"` (Rust) or re-vendor at v1.4.0 (Shelf, Wheel: Wheel still vendors an
   old Qt module and needs it for shortcut.used), cargo update -p arcade-link, sync-design, then:
   - Find: replace local FirstFrames and overlay constants with Link's; shortcut.used.
   - Look: publish shortcut.used (stub in link.rs).
   - Wheel: publish shortcut.used on trigger.
3. Release each app with tag.yml rc -> Release -> Gates -> Promote; merge apps with `merge`, Link and catalog squash,
   explicit messages, no attribution.

## Local build notes
- Qt apps (Wheel, Shelf): Qt 6.8; on a conda-style Qt prefix pass `-DPKG_CONFIG_USE_CMAKE_PREFIX_PATH=OFF`; Wheel
  without layer-shell-qt needs `-DARCADE_REQUIRE_LAYERSHELLQT=OFF` (dev only). Each repo's `scripts/check` runs
  what CI runs.
- clang-format 18 misformats a whole test file when a test function holds `#ifdef`: use a runtime check instead.
