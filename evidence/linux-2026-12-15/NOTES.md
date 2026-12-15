# Linux live-test notes (headless sway 1.9, Ubuntu 24.04, isolated HOME=/tmp/arcade-home)

Harness: sway headless (pixman), swaybar as tray host (StatusNotifierWatcher), grim screenshots,
wtype keys (with one persistent virtual keyboard held open), a persistent wlr virtual pointer for clicks.
Sway has no GlobalShortcuts portal and no Hyprland IPC, so apps fall back to "bind this command" there.

## Wheel (build 87e10b6, Qt 6.8.3 + LayerShellQt 6.4.6)
- ctest: 26/26 pass (new triggerPublishesShortcutUsed included).
- Settings opens; tray item registered; manifest F8.
- Recorder: Ctrl+Alt+F -> "Arcade Find already uses Ctrl+Alt+F." + Take it from Find / Choose another.
- Take it from Find: Wheel manifest Ctrl+Alt+F; Find manifest "" and Find settings "".
- Any chord: Super+Alt+K recorded (manifest Alt+Super+K).
- Backspace while recording clears: "No shortcut", manifest "".
- Ctrl+Alt+J survives --quit + relaunch.
- Window close: process stays, tray item stays; RSS 152 MB right after close, 49 MB after 20 s.
- Fixed: welcome card said "Hold F8" with no trigger set (87e10b6).

## Find (build f0b38f0)
- cargo test: all pass (incl. resident --toggle -> shortcut.used e2e); clippy -D warnings clean.
- Settings opens (welcome, then Shortcuts); cleared state: "None" + "No shortcut. Another app took it or it was cleared".
- Recorder: F8 -> "Arcade Wheel already uses F8." + Take it from Wheel / Choose another.
- Take it from Wheel (Wheel running hidden): Find manifest F8, Wheel manifest "" and settings "".
- F8 survives --quit + relaunch. Sway: status "Not active yet" + the --toggle command to bind (correct for sway).
- Any chord: Ctrl+Alt+Shift+G.
- Window close: resident stays, tray item stays; 25 MB RSS. Overlay opens via --toggle; fallback rows shown.
- Fixed: status line stayed "No shortcut" after recording a key until page change (f0b38f0).
- Live: app.event subscription saw shortcut.used from Find (text show, via --toggle) and Wheel (text trigger, via --press); see shortcut-used-live.txt

## Control (build c35676b)
- Settings opens (Linux defaults Super+U / Shift+Super+U); tray item registered. (01)
- Recorder listens and takes any chord (Ctrl+Alt+P recorded) (02, 11). Control keeps `allow_clear: false`: Backspace
  gives "Include Ctrl, Alt or Super, or use a function key." A key is cleared only by another app taking it.
- F8 → "Arcade Wheel already uses F8." + Take it from Wheel / Choose another (03); Take it from Wheel: Control apps=F8,
  Wheel trigger="" in both manifests and in Wheel's Settings (04). Wheel then took F8 back: Control apps="" (05, 06).
- Bugs found live and fixed in c35676b:
  - Escape while recording left Settings (07) → now cancels only the recorder (09 → 10).
  - Welcome card read " opens your apps…" with no key → names only keys that are set (12).
  - Cleared row showed only a "None" chip → "No shortcut. Another app took it or it was cleared: record one…" (08).
- Ctrl+Alt+P survives quit and relaunch (manifest + welcome card, 12).
- Closing the window keeps the process and its tray item; RSS 72 MB (stable over 20 s).
- `cargo test --workspace --locked` all pass; clippy -D warnings clean.

## Lens (build 4682a5e)
- First run shows "Arcade Lens is ready" (01); Settings › Shortcuts (02, 03) with the sway notice ("This desktop doesn't
  let apps register global shortcuts…") and the `--capture` command to bind.
- Recorder listening (04). Ctrl+Alt+Shift+G → "Arcade Find already uses Ctrl+Alt+Shift+G." + Take it from Find / Choose
  another (05). Take it from Find: Lens capture=Ctrl+Alt+Shift+G, Find show="" in both manifests (06).
- **Bug found and fixed (4682a5e):** clearing the shortcut (Backspace/Delete while recording, or another app taking
  it) came back as Ctrl+Alt+Shift+L: settings.toml dropped the key and serde's default refilled it (07c shows the
  revert). Now stored as `activation_shortcut = ""`, manifest keeps `capture` with "" (SPEC 8.5), and the row says
  "None" + "No shortcut. Another app took it or it was cleared: record one, or start a capture from the tray." (08),
  still cleared after a restart (09). Tests: lens-core `a_cleared_shortcut_survives_a_reload`, link
  `a_cleared_capture_shortcut_stays_listed_with_no_keys`.
- Escape while recording cancels only the recorder (10).
- Key survives quit and relaunch (11 → 12).
- Closing Settings keeps the resident and its tray item; resident RSS 4.8 MB (Settings runs in its own process).
- Capture overlay not exercised: no `org.freedesktop.portal.Screenshot` in this headless sway (13 is blank; log says so).
- `cargo test --workspace --locked` all pass; clippy -D warnings clean.
- Harness note: 07/07b/07d are injection misses (the keyboard holder had died, so the seat's keyboard flapped per
  wtype call); with the holder back every key landed.

## Finding: egui apps can't record Super on Linux (Control, Find, Lens)
- Super+Alt+K recorded in Lens as **Alt+K** (11). egui-winit 0.33.3 (lib.rs:485-490) sets `mac_cmd`/`command` from
  Super only on macOS, so on Linux egui never sees Super; Link's egui `ShortcutRecorder` uses toolkit events on Linux
  (`hotkeys::record()` is Windows-only). A bare Super+U records as "U" → "Include Ctrl, Alt or Super…".
- Not a regression (pre-existing). Wheel (Qt) records Super, and Tools records it since 5a1a5b8 (see Tools), so Tools
  can set any app's Super chord over Link. egui exposes no Super key event at all on Linux (no Key variant, no
  modifier bit), so a real fix needs an egui-winit patch in every egui app; not done here.

## Tools (build 5a1a5b8, WebKitGTK webview)
- Harness: from here keys go through `bin/vkbd.py`, a persistent virtual keyboard with a standard US keymap and real
  evdev keycodes. wtype's synthetic keymap gave webviews wrong `event.code` (its first key got keycode 9 = Escape, so
  Super+Alt+K showed as Alt+Escape, 04).
- Settings opens (01); Tools hosts the other apps' tray entries (one tray item while it runs). Shortcuts › Arcade lists
  every app's key; cleared ones read **No shortcut** (02, 10).
- **Bug found and fixed (5a1a5b8):** WebKitGTK sends Super's own keydown (`key=Super code=OSLeft`) but `metaKey` stays
  false on the keys pressed with it (confirmed with a WebKitGTK probe page), so Tools recorded Super+Alt+K as Alt+K
  (06 shows the old build hitting "Arcade Lens already uses Alt+K."). chords.ts now tracks the held Super key (cleared
  on blur). New UI check "Super is recorded when the engine leaves metaKey off (WebKitGTK)". Live: Find set to
  Super+Alt+K from Tools; Find's manifest and settings.json update (08).
- F8 for Find → "Arcade Wheel already uses F8." + Take it from Wheel / Choose another (09); Take it: Find=F8,
  Wheel="" in both manifests, Wheel row "No shortcut" (10).
- Escape cancels the recorder (11 → 12). State is the same after a Tools restart (13).
- Closing the window keeps Tools resident in the tray, WebKit processes exit; RSS 49-51 MB (`--status`: background).
- `scripts/check` passed end to end before the fix (typecheck, build, 55 UI checks, ui-size, verify-vendored/design,
  notices, versions, shortcuts, docs, fmt, clippy, Rust tests in Link's e2e desktop session); after it typecheck, build
  and all 56 UI checks pass.

## Shelf (build 3457999, Qt 6.8.3)
- ctest 20/20 pass; qmllint gate clean after the fix.
- Settings opens (01), Shortcuts page (02) with the sway note ("bind arcade-shelf --toggle in your desktop settings").
- F8 → "Arcade Find already uses F8." + Take it from Find / Choose another (04); Take it: Shelf=F8, Find="" (05).
- Recorder takes Super (Qt sees it): Super+Alt+J → manifest "Alt+Super+J" (06).
- Backspace clears → "No shortcut" + "No global shortcut", manifest "" (07); still cleared after a restart (08).
- **Bug found and fixed (69e1f19):** with no shortcut the welcome card read "Press  to open it from anywhere." (07); now
  "Pick a key under Shortcuts to open it from anywhere." (08).
- Escape stops the recorder and stays in Settings (09). Ctrl+Alt+S survives quit and relaunch.
- Closing Settings keeps Shelf resident with its capsule; its tray entry is hosted by Tools (`"tray":"hosted"`);
  RSS 36 MB, 29 MB after 15 s.

## Clipboard (build 196e6b5 + 6cf9af0, Flutter 3.47 + Rust core)
- `scripts/check flutter` 92 tests, Rust workspace 126 tests, fmt/clippy clean; `scripts/build-linux.sh` builds.
- Plain Wayland (sway): by design there is no recorder; Settings shows the hint to bind `--overlay` (01–03).
  The recorder and global grab run on X11 (keybinder), so the shortcut tests below ran under Xvfb :5 (04 on).
- **Bug found and fixed (196e6b5): Super was dropped.** Flutter reports Linux Super as the logical `superKey`, not
  Meta, so Super+Alt+K recorded as Alt+K and collided with Lens (06). The recorder now reads Super from the held keys.
- **Bug found and fixed (196e6b5): Super chords could not register on X11.** The vendored keybinder plugin mapped
  "meta" to GDK_META_MASK (which shares Mod1 with Alt), so Super+Alt+K failed with the misleading "That shortcut
  is already in use" (08). It now maps to GDK_SUPER_MASK; Alt+Super+K registers (12) and the global grab opens the
  picker (13).
- **Bug found and fixed (196e6b5): the manifest published "CTRL+ALT+V".** It now publishes SPEC 8.5's canonical
  `Ctrl+Alt+V`. 6cf9af0 updates the folder-migration CI test, which still expected the old form.
- Alt+K → "Arcade Lens already uses Alt+K." + Take it from Lens / Choose another (16). Take it cleared Lens's key, but
  Clipboard showed "Lens didn't give up" (17): **Link bug, fixed in Link a1a82ea** (see below). Clipboard gets it at
  the v1.4.0 re-pin.
- Alt+Super+K survives quit and relaunch (18). Escape cancels recording (19–20). Backspace clears → "No shortcut",
  manifest "" (21), still cleared after a restart (22).
- Closing the window keeps Clipboard running in the tray (23); its tray entry is hosted by Tools.
- Memory (release, Xvfb): RSS 176–187 MB with the window closed, 151 MB PSS in the background. That is above the
  105/130 budget but matches the released v1.2.1 Gates measurement (RSS 150.6 / PSS 146.6), so it is not a regression.

## Link fix found while testing (a1a82ea, Link PR #106)
- `release_from_peer` (Rust and Qt) treated a peer's answer `applied: false, via: manual` as a refusal. Every app off
  Hyprland answers a clear that way, so "Take it from <App>" always failed on sway, GNOME and KDE even though the
  peer had let go. A clear now counts as released unless the peer answers with an error; SPEC 8.5 says so; Rust tests
  (140) and Qt tests (10/10) cover cleared, manual, error and missing peers.

## Box (build bca57c4, Tauri/WebKitGTK)
- Workspace tests: 345 pass. Two fail only in this container: `installed_poppler_*` find "No compatible Poppler
  provider" because the image replaces pdfdetach/pdftoppm with shims that print no version. CI has a real Poppler.
- svelte-check, npm tests 38/38, layout/keys/fit/a11y checks, version/docs/vendored/licence checks all pass.
- sway has no XDG GlobalShortcuts portal, so Box can't make the key live and says so. **Bug found and fixed:** it then
  showed "No shortcut" although a key was saved (01). It now shows the saved key (02), in canonical form (03).
- **Bug found and fixed: Box lacked the Link 1.4 shortcut flow.** The old UI offered "Use anyway" (06) and Box refused
  `shortcuts.set ""` from peers. Box now has the shared recorder: Super is tracked by hand because WebKitGTK never
  sets metaKey (05); there is a backend conflict check with Take it from <App>; Backspace/Delete clear; Escape cancels;
  and peers can clear its key.
- Ctrl+Alt+P → "Arcade Control already uses Ctrl+Alt+P." + Take it from Control (08, 10). With the current Link pin
  this showed the same false refusal (09). Built against the fixed Link, Box gets Ctrl+Alt+P and Control's manifest
  becomes "" (11).
- Backspace clears → "No shortcut", manifest "" (12), still cleared after a restart (13). A Link `shortcuts.set ""`
  from a peer is applied (14). Escape cancels recording (15–17).
- Closing the window keeps Box in the tray (18). The WebKitWebProcess (392 MB PSS just after close) is released 15 s
  later; Box is then 67 MB PSS (debug build).

## Look (release build 7c32baa+d3735ae, then debug build af11806 with Link v1.4.0; Tauri/WebKitGTK)
- Local `scripts/check`: format, typecheck, build, version/docs/vendored/design/notices checks, fmt, clippy, 128 lib
  tests, UI checks (28 Settings states, light/dark, 100/125 %), behaviour, link_consumer (8), real Shelf peer, e2e
  build all pass. Environment-only failures here: `sanitize.mjs` (this image's Chromium aborts with signal 6 on that
  launch, also without these changes) and `check-native.py` ("Wrong viewer for clip.mp4": no H.264 decoder in the
  image's GStreamer). a11y failed once on a dark contrast check and passed on two re-runs with and without the re-pin.
- Settings opens (01) on General; Shortcuts (02) shows Ctrl+Alt+Shift+Space and the sway binding hint.
- Recorder takes Super: Super+Alt+K → manifest "Alt+Super+K" (03–04).
- Ctrl+Alt+P → "Arcade Control already uses Ctrl+Alt+P." + Take it from Control / Choose another (05). With the old
  Link pin, Control let go (manifest "") but Look said "Arcade Control didn't give up the shortcut" (06): the Link bug
  fixed in v1.4.0. With v1.4.0 (14–15) Look gets Ctrl+Alt+P and Control's manifest is "".
- **Bug found and fixed (d3735ae):** on Wayland without native shortcuts, Backspace failed with "Couldn't change the
  shortcut … native shortcuts are unavailable" (09, 11), and a peer's `shortcuts.set ""` got the same error, so Take
  it from Look could not work on sway/GNOME/KDE. Now a clear is saved and answered `via: manual`: "No shortcut" (16),
  setting "", still cleared after a restart (17); a peer's clear answers manual, which Link 1.4 counts as released.
- **Bug found and fixed (8223c5f):** a cleared shortcut disappeared from Look's manifest (`"shortcuts": []`) instead
  of being listed with an empty accelerator (SPEC 8.5).
- Escape cancels recording and stays in Settings (09–10). Alt+Super+K survives quit and relaunch (12).
- Closing the window keeps Look running with its own tray item (Tools not running) (13); RSS 39 MB / PSS 38 MB
  20 s after close (budget 50/70).

## Clipboard re-check with Link v1.4.0 (build 266fd02, X11)
- Ctrl+Alt+P → "Arcade Control already uses Ctrl+Alt+P." + Take it from Control (27). Take it → "Shortcut updated.",
  Clipboard holds Ctrl+Alt+P and Control's manifest is "" (28): the false "didn't give up" (17) is gone.
- Restored afterwards: Clipboard Ctrl+Alt+V (Reset to default), Control Ctrl+Alt+P.

## Tools perf budget on PR #93 (CI AppImage of 02d08b0, Link's perf_budget.py under Xvfb)
- CI's first run failed `open_wakeups 23.6 > 20` (main's last six runs: 12.0–14.2). The re-run of the same commit
  passed at 15.9 (show 580 ms, cold start 645 ms, disk 399.7/400 MB).
- Locally, same AppImages: main 12.5 and 11.2, branch 16.9. Per-thread sampling (`bin/opentrace.py`,
  `bin/opentimeline.py`): nothing polls; with the window open both builds idle at ~0.6 wakeups/s. The metric is
  dominated by one-time work right after the window opens from `--background` (about 3,600 context switches in the
  first 3 s on the branch vs 2,560 on main: more Tauri commands and an index rebuild) and by a burst ~40 s later that
  main has too (the shortcut index is rewritten, waking the file watcher and the tray). On a slower runner the
  opening burst runs past the harness's 5 s settle and lands in the 60 s average, hence the spread.
- Not a regression in idle behaviour; the opening burst is larger than main's. disk_mb is 0.3 MB under its budget.
