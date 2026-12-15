#!/usr/bin/env python3
"""opentimeline.py APPIMAGE: background then open; per-5s wakeups of the top threads for 60 s."""
import os, sys, time, collections
sys.path.insert(0, '/home/user/link-v1.4.0/tools/fleet'); sys.path.insert(0, os.path.dirname(__file__))
import perf_budget as pb
from opentrace_lib import snap
s = pb.Session(os.path.abspath(sys.argv[1]), 'tools', [], '^Arcade Tools$')
try:
    s.install(); s.start('--background'); time.sleep(20)
    ms, w = s.time_to_window(); print(f'shown in {ms:.0f} ms', flush=True)
    prev = snap(s); t0 = time.time()
    for i in range(13):
        time.sleep(5); cur = snap(s); agg = collections.Counter()
        for k, (n, v) in cur.items(): agg[n.split('/')[1]] += v - prev.get(k, (n, 0))[1]
        prev = cur
        print(f'{int(time.time()-t0):3d}s total {sum(agg.values())/5:5.1f}/s  ' + '  '.join(f'{k}={v/5:.1f}' for k, v in agg.most_common(5)), flush=True)
    for dp, dn, fn in os.walk(s.root):
        for f in fn + dn:
            q = os.path.join(dp, f)
            try: m = os.lstat(q).st_mtime
            except OSError: continue
            if m > t0 + 15: print(f'  {m - t0:6.1f}s  {os.path.relpath(q, s.root)}')
    s.close(w); s.quit()
finally:
    s.cleanup()
