# Arcade premium plan: handoff (2026-12-12, 22:10 UTC)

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
Every repo below has `wip/premium-handoff` pushed at the same commit as its working branch. Continue on the working
branch (it has the PR), not on the handoff branch. The last commits titled "Work in progress on the premium plan" are
unreviewed and may not build.

| Repo | Working branch (base main) | Head | PR | CI at head (22:04 UTC) | Version |
|---|---|---|---|---|---|
| Arcade-Link | premium/link-1.4 | 66f97dc | none yet | not run | 1.4.0 |
| Arcade-Find | premium/find-fallbacks-motion | c04f7b4 | #47 | red: check ubuntu/macos/windows and the settings screenshots (WIP doesn't build yet); green at b85da55 | 1.2.0 |
| Arcade-box | premium/box-1.3 | 75d533b | #84 | green | 1.3.0 |
| Arcade-clipboard | premium/picker | 32d7679 | #55 | red: Linux build and AppImage smoke (WIP; earlier also the packages.microsoft.com apt 403) | 1.3.0 |
| Arcade-look | premium/look-1.2-more | d070757 | none yet | not run | 1.2.0 (rc.1 exists, no stable) |
| Arcade-wheel | premium/ring-surfaces-motion | 02d7302 | #36 | green | 1.4.0 |
| Arcade-Shelf | premium/tiles-motion | de81550 | #33 | at c7c4442 macOS failed UiTest::withoutACompositorTheSurfaceFillsTheWindow '!frames.isEmpty()'; WIP head unchecked | 1.4.0 |
| Arcade-control | premium/control-1.1-more | 6ef1a96 | none yet | not run | 1.1.0 (rc.1 exists, no stable) |
| Arcade-tools | premium/tools-10x | 026c3c6 | #93 | red: appimage check (red since e3f9671, real cause not found yet; its cargo tests pass) and macOS dmg check (new with WIP) | 1.3.0 |
| Arcade-lens | premium/lens-1.3 | 11300d6 | #60 (supersedes #57/#58/#59) | red: test on all three OSes (WIP); green at e18f750 | 1.3.0 |
| Arcade-catalog | (none yet: premium/install-contract to do) | 90822bb | none | - | - |

Already released or merged earlier: Link 1.3.5 (motion v2), Control 1.1.0-rc.1, Look 1.2.0-rc.1. Tools #93 already
has the catalog install contract, Control showing at once on a fresh install, and the Control tray fix.

## What each WIP diff holds and what's left
Shared items for every app are PERF-3 (status.firstFrameMs {last,p95,samples}), Restart moved into a Troubleshooting
tray submenu, shortcut.used app.event, a one-card welcome plus a What's new card, the macOS Option+Command family for
new installs, overlay text of 14 px or more, and Hyprland single animation. Check each app for all of them.

- **Link**: SearchItem/SearchAction types, ranking, FirstFrameStats and search/rank vectors are done (0a55e61). Plus
  WIP. Left: SPEC/ARCADE_APP/NEW_APP_SPEC text (including the catalog `install` object as Tools reads it), server
  handler registration, snapshot write/read, the Qt module, conformance (PERF-3 advisory, UI-3, search manifest),
  design RESULT_CARD.md, SHORTCUTS.md, the OKLCH ramp with a "more contrast" variant, CHANGELOG, a draft PR, then the
  1.4.0 release.
- **Find**: fallback rows, open motion and firstFrameMs in --status are done. WIP: launcher sizing, root search, Ctrl+K
  panel and the preview pane, partial. Left: make it build, finish the root search (live within 120 ms plus snapshot,
  merged by mergeKey), the look.inspect preview, aliases and peer frecency, and the shared items.
- **Box**: learned ranking, two-line rows, motion, one verb per app (handoffs to Lens and Clipboard), browse vs
  searchable tools, aliases and the core search provider are done. Left: wiring the live provider into Link, the
  result card UI, Island PERF-3, the shared items, Mica/vibrancy, docs.
- **Clipboard**: ranking, filters, Space -> Look and motion are done. Left: the apt fix (remove the runner's
  microsoft-prod list before apt-get update in every job), make the WIP build, Flutter kit feel, the live provider
  with privacy rules, picker PERF-3, the shared items.
- **Look**: PERF-3 timing, 60 s grace and the What's new backend are done (ca0d989). Left: the AppImage size cut with a
  CI size check, the look.inspect thumbnail option, Option+Command+Y on macOS, the shared items, a PR.
- **Wheel**: accent ring and 150 ms open are done; green. Left: light/dark petal shots, slot suggestions from Control's
  snapshot, picker frecency, PERF-3, the shared items.
- **Shelf**: tiles and spring motion are done. Left: find the cause of the macOS UI failure, Send to Shelf as the
  default target, the live provider, aliases, PERF-3, the shared items.
- **Control**: core search snapshot, aliases, onboarding, first-frame stats and the macOS family are in core
  (c3d392e). Left: real app icons per platform, UI wiring, the snapshot writer and search.run on its Link server,
  a PR.
- **Tools**: core first-frame record, shortcut.used reading, the Option+Command offer, quiet updates for new installs,
  and tour and What's new preferences are done (1916037). Left: the appimage and dmg checks, the tour UI, the printable
  shortcut sheet, a warm window under 200 ms, tray Troubleshooting, rollback, Mica, docs. Catalog: branch
  premium/install-contract to document and validate the `install` object.
- **Lens**: #57/#58/#59 are combined, with the apt fix and one CHANGELOG section (e18f750, green). The WIP adds the
  result card and history and turned CI red. Left: make it build, platform drag-out (skip safely where not doable),
  a month of capture history, the shared items.
