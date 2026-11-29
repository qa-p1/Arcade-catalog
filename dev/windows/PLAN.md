# Arcade on Windows: the complete run

A local agent on a fresh Windows 11 PC takes every Arcade app from zero (the latest releases, downloaded like a
user would) to a complete, working Windows experience. It finds what is broken or missing, fixes or builds it,
ships each fix through the normal release flow, and ends with a report. The owner is not at the PC during the run.

The prompt to paste is at the end ("The prompt").

## Scope: everything

Every app is in scope, at its current release. Do not go back and fix old releases; make the newest version work
completely on Windows.

| What | Repository | Windows release today |
|---|---|---|
| Arcade Tools (installs, updates and removes the apps; Everywhere page; Arcade helper) | qa-p1/Arcade-tools | `Arcade-Tools_<v>_x64-setup.exe` |
| Arcade Box | qa-p1/Arcade-box | `Arcade-Box_<v>_x64-setup.exe` |
| Arcade Lens | qa-p1/Arcade-lens | `ArcadeLens-<v>-windows-x64-setup.exe` and `-portable.exe` |
| Arcade Look | qa-p1/Arcade-look | `Arcade-Look_<v>_x64-setup.exe` |
| Arcade Find | qa-p1/Arcade-Find | `Arcade-Find-<v>-x64-setup.exe` |
| Arcade Shelf | qa-p1/Arcade-Shelf | `Arcade-Shelf-<v>-windows-x64.exe` |
| Arcade Wheel | qa-p1/Arcade-wheel | `ArcadeWheel-<v>-Windows-x64-Setup.exe` and `.zip` |
| Arcade Clipboard | qa-p1/Arcade-clipboard | `Arcade-Clipboard_<v>_windows_x64-setup.exe` |
| Arcade for browsers (extension) | qa-p1/Arcade-browser | `Arcade-browser-chromium-<v>.zip`, signed `Arcade-browser-firefox-<v>.xpi` |
| Arcade Link (shared library, the helper, the catalog protocol) | qa-p1/Arcade-Link | tags only; built into the apps |
| Catalog (app list, site selectors, plans) | qa-p1/Arcade-catalog | `catalog.json` |

Windows 11 x64 is the target. Windows 10 should keep working: use no Windows 11-only API without a fallback, and
say in the report what was not checked on Windows 10.

Read before starting: `dev/everywhere/PLAN.md` (sections on Windows: Explorer verbs under
`HKCU\Software\Classes\SystemFileAssociations\<ext>\shell\Arcade…`, "Send to → Arcade", native messaging keys
`HKCU\Software\<vendor>\<browser>\NativeMessagingHosts\dev.arcade.helper` and
`HKCU\Software\Mozilla\NativeMessagingHosts\…`), `dev/everywhere/HANDOFF.md`, `dev/everywhere/LOCAL-PROMPTS.md`
(prompt C is the older, check-only version of this run), and in every repository its README, `docs/user/`,
CHANGELOG and release docs.

## The owner's part (before leaving the PC)

1. Fresh Windows 11 install, admin account, all Windows updates installed.
2. Settings → System → Power: screen off and sleep set to **Never** (plugged in).
3. Settings → Windows Update: **Pause updates** for the longest offered, so no restart lands mid-run.
4. Install with winget (PowerShell as admin), then log in:
   ```powershell
   winget install --id Git.Git -e; winget install --id GitHub.cli -e; winget install --id OpenJS.NodeJS.LTS -e
   ```
   ```powershell
   gh auth login
   ```
   Then install Claude Code (log in with `claude auth login`) and T3 Code (`winget install T3Tools.T3Code`, or its
   GitHub release), open T3 Code, start a Claude session with full permissions (no approval prompts), choose a
   working folder such as `C:\arcade-run`, and paste "The prompt".
5. If usage limits stop the run, it waits until someone sends "continue" in T3 Code; everything done so far is saved
   in the progress file, so nothing is lost.

## Rules (the same as every Arcade session)

- **Allowed on this PC:** installing, updating, uninstalling and reinstalling anything (apps, browsers, build tools),
  admin rights, registry and system settings, reboots. The PC exists for this. The owner's other computers: nothing.
- Commits as `git -c user.name=Claude -c user.email=noreply@anthropic.com commit`; **no** Co-Authored-By, session links
  or "Generated with" lines in commits, PR bodies or comments. No model names in repository files.
- Work on a branch named `local/windows` in each repository (new branch name per follow-up PR if one merged:
  `local/windows-2`, …); never push to main; open PRs with `gh pr create`.
- Merge only when every check on the PR's head is green: apps `gh pr merge --merge --match-head-commit
  (git rev-parse HEAD)`; Link, catalog and Arcade-browser `--squash`.
- Never skip, disable or loosen a test to get green. At most one re-run per job, and only for a verified
  infrastructure failure (runner lost, network to a mirror); "flaky" is not a cause: find the cause.
- At most 3 app repositories with open PRs or releases in flight at once.
- Releases: `tag.yml` (rc tag, sha on main) → Release → Gates (previous = the current stable; Tools also `update-from`
  an earlier rc prerelease) → Promote → byte check with GitHub's asset digests
  (`gh api repos/qa-p1/<repo>/releases/tags/<tag> -q '.assets[]|"\(.name) \(.digest)"'`, rc vs stable) → docs PR
  (CHANGELOG dated, STATUS, PROGRESS with run links). Each repository's release docs have the exact inputs.
- Batch fixes: one release per app with all its Windows fixes, not one release per bug, unless a bug blocks testing.
- Never put secrets in files, logs or chat; never print a token. The owner's email never goes into a repository.
- If something needs the owner (a phone, a certificate, a paid account), write it in the report and move on.

## How to see and drive the desktop

The owner is away, so the agent is the user. Use:

- **Screenshots** (PowerShell `System.Windows.Forms` + `System.Drawing` to capture the screen to PNG) and read them,
  to see what a user sees. Save the ones that show a bug under `C:\arcade-run\shots\` and attach them to the report.
- **UI Automation** to click, type and read windows (Python `pywinauto` with the `uia` backend, or FlaUI), plus
  `SendKeys`/`keybd_event` for global hotkeys.
- **Playwright** for browser pages (Edge `channel: 'msedge'`, Chrome, Firefox), and the real browsers themselves for
  the extension install steps (Load unpacked and the `.xpi`), as a user would.
- Event Viewer, each app's log folder, `Get-Process`, `reg query`, `Get-ChildItem` to confirm what the UI claims.

## The run

Keep `dev/windows/PROGRESS.md` in Arcade-catalog on branch `local/windows`, with a **draft** PR "Windows run
(progress)". After every step: what was done, what was found, links to PRs and runs, what is next. Push it each time.
A new session reads it first and continues from "Next".

### Phase 0: Prepare

1. Clone all eleven repositories into `C:\arcade-run\src\`.
2. Install what building and testing need, as each repository's CI and docs say (for example Rust via rustup with the
   MSVC toolchain and Visual Studio Build Tools' C++ workload, Node, Python, Flutter for Clipboard, Qt where Link's
   Qt parts need it). Add a Defender exclusion **only** for `C:\arcade-run\src` (build speed); never for the
   installed apps, whose real-user behaviour is under test.
3. Install the browsers people use: Edge (built in), Chrome, Firefox, Brave, Vivaldi (winget).
4. **Gap list:** for every app, list each feature from its README and `docs/user/` and whether Windows has it, has
   it differently, or lacks it (examples to check: Look's Space in Explorer, Lens' screen capture and pin menu,
   Box's downloader and tools, Find's indexing of Windows paths, Shelf's drag out, Wheel's hotkey and slots,
   Clipboard's hotkeys, tray and sync, Tools' tray resident, updates and autostart, the helper's Explorer verbs,
   Send to and native messaging). Write the list to PROGRESS.md. Everything marked "lacks" that a Windows user
   would expect gets built in Phase 3, unless it needs a code-signing certificate (see "Out of reach").

### Phase 1: From zero, as a user

1. In Edge, open `https://github.com/qa-p1/Arcade-tools/releases/latest`, download the setup.exe, check its SHA-256
   against `SHA256SUMS`, run it (SmartScreen: "More info → Run anyway", as an unsigned app requires today; record
   exactly what a user sees), install.
2. From Tools, install **every** app. For each: the install, first start, tray icon, start menu entry, autostart
   setting, uninstall entry in Settings → Apps, and Tools showing it installed with the right version.
3. Record every error, crash, wrong text, slow step, missing icon or confusing moment.

### Phase 2: Every feature of every app

Go through each app's `docs/user/` and README as a checklist, on Windows, end to end. At least:

- **Tools:** install, update, remove each app; Everywhere page (helper Start/Stop, pins, defaults, where results go);
  Browsers rows and **Add to <browser>** for Edge, Chrome, Brave, Vivaldi, Firefox; tray resident; self-update;
  "Uninstall everything".
- **Box, Lens, Look, Find, Shelf, Wheel, Clipboard:** every window, setting, hotkey, menu, tray action, file type,
  import/export, notification and the actions each one offers to Explorer and the browser.
- **Explorer (the helper):** right-click and "Show more options" on PNG, JPG, WEBP, GIF, PDF, MP4, MKV, MP3, WAV,
  DOCX, XLSX, CSV, TXT, ZIP, a folder, several files together, files with spaces and non-Latin letters in the name,
  long paths (> 260 characters), files on another drive and on a network share if one can be made locally; "Send to →
  Arcade"; pinned actions; one-click and form actions; output location; the progress window (minimize, finish
  notification, Open, Show in folder, cancel).
- **Look in Explorer:** Space on a selected file, the global shortcut, every file type Look previews.
- **The extension in Edge, Chrome, Brave, Vivaldi and Firefox:** install both ways (from Tools and by hand); Connected
  in Tools and Test connection in the extension; right-click on image, link, video, audio, selected text ("12 USD",
  "5 mi", "6*7", a date), page and PDF; the button over pictures; the YouTube Download button (MP4 720p and MP3
  audio only) on a real video; the popup (Alt+Shift+X), its search, actions without input, a file picked there;
  the address bar keyword (`a` + space); download notifications; settings; Clipboard's "Send to my devices".
- **Clipboard sync:** pair with a second Clipboard (a second Windows user on this PC, or a Linux VM with the
  Linux release if that is quicker); a phone is the owner's part.

### Phase 3: Fix and build

For each finding, smallest first within each app:

1. Reproduce it, find the cause, and write a test that fails first (unit, the app's e2e, or the Windows CI job).
2. Fix it, or build the missing piece. Windows code goes behind the platform's normal `cfg`/conditional so Linux and
   macOS behave exactly as before; their CI must stay green.
3. Where Windows has no automated test yet for something fixed here, add one to the app's Windows CI job when
   GitHub's Windows runners can run it.
4. PR → green → merge → release (batched per app) → byte check → docs PR.
5. Update the installed app **through Tools**, the way the owner will, and confirm the fix on this PC. This also
   tests the update path from the previous release.

### Phase 4: Edge cases

All with the latest releases, after Phase 3's fixes:

- A **standard (non-admin) local user** (create one with `net user`): Tools and every app install and run per user.
- A user name with a space and non-Latin letters (create a second user, for example `Test Ünïcode`).
- Desktop and Documents moved to another folder (as OneDrive does) and a default download folder on another drive.
- Two monitors or a virtual second display with different scaling (100% and 150%), moving windows between them; one
  display at 200%.
- Dark, light and a high-contrast theme; text size 150% (Accessibility → Text size).
- Sleep and resume, signing out and in, a reboot: helper and tray apps come back, hotkeys still work, Connected again.
- No internet (adapter disabled) and a slow connection: clear messages, no hangs; downloads resume or fail cleanly.
- Windows Defender real-time protection on (the default): no quarantined files, no blocked actions.
- Two Arcade actions at once, a very large file (> 4 GB), an empty file, a read-only file, a file another program has
  open.
- Updating an app while it runs; Tools updating itself while apps run.
- "Uninstall everything", then check nothing is left: Explorer menus, Send to, `HKCU\Software\Classes\…\shell\Arcade*`,
  each browser's NativeMessagingHosts key, startup entries, scheduled tasks, `%APPDATA%`/`%LOCALAPPDATA%` folders
  (other than what each app documents it keeps), start menu. Then reinstall from zero: everything works again.

### Phase 5: Report and handoff

1. `dev/windows/REPORT.md`, in plain English for the owner: what works, what was broken and is now fixed (with PR and
   release links), what was built new, what is still open and why, what needs the owner, what was not checked on
   Windows 10, and the screenshots that matter.
2. Update `dev/everywhere/HANDOFF.md` ("Windows run" section: done and next).
3. Put PROGRESS.md and REPORT.md in the catalog PR, mark it ready, merge it when green (squash).
4. Leave every app on this PC installed at its newest release, updated through Tools.

## Out of reach (record, don't attempt)

- **Code signing:** no certificate exists, so installers stay unsigned (SmartScreen warns) and Windows 11's top-level
  context menu (a signed sparse package with `IExplorerCommand`) waits for stage 9. The "Show more options" menu and
  "Send to" are the Windows menus until then. Do not add self-signed certificates to the releases.
- **Stores:** no Microsoft Store, Chrome Web Store or Mozilla Add-ons listing (the owner's choice): Chromium browsers
  load the extension unpacked, Firefox gets the signed unlisted `.xpi`.
- **A real phone** for Clipboard pairing and Send to my devices: the owner's part.

## The prompt

Paste this into T3 Code on the Windows PC:

```text
You are on a fresh Windows 11 PC that exists only for this job; you have full admin rights and may install, change,
uninstall and reboot anything on it. Nobody is at the PC; do not wait for answers. Make every Arcade app work
completely on Windows: Tools, Box, Lens, Look, Find, Shelf, Wheel, Clipboard, the Arcade helper and Explorer menus,
and the browser extension in Edge, Chrome, Brave, Vivaldi and Firefox.

1. Clone qa-p1/Arcade-catalog into C:\arcade-run\src and read dev/windows/PLAN.md fully. Follow it exactly: its
   rules, then Phase 0 to Phase 5.
2. If dev/windows/PROGRESS.md exists on the catalog's local/windows branch, read it first and continue from its
   "Next"; otherwise start at Phase 0 and create it.
3. Keep PROGRESS.md updated and pushed after every step, so a new session can continue if this one stops.
4. Finish with dev/windows/REPORT.md in plain English: what works, what you fixed or built (with links), what is
   still open, and what needs me.
```
