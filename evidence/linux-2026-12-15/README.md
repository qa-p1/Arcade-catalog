# Arcade premium upgrade: Linux evidence (2026-12-15)

Live tests of every app's shortcut flow on Linux, run in a cloud container with headless sway 1.9 (and Xvfb for
Clipboard's X11 path), against the premium branches and then against Arcade Link v1.4.0. `NOTES.md` has the results
per app; the numbered screenshots in each folder are the ones it cites. `harness/` holds the helper scripts used
(virtual keyboard and pointer, the per-thread wakeup sampler for the Tools perf budget); they refer to the paths of
that container.
