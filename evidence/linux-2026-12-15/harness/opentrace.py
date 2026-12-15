#!/usr/bin/env python3
"""opentrace.py APPIMAGE: perf_budget's background-then-open flow, with per-thread wakeups (name) over 30 s."""
import os, sys, time, collections
sys.path.insert(0, '/home/user/link-v1.4.0/tools/fleet')
import perf_budget as pb
def snap(s):
    out = {}
    for pid in s.pids():
        try:
            for t in os.listdir(f'/proc/{pid}/task'):
                d = dict(l.split(':\t', 1) for l in open(f'/proc/{pid}/task/{t}/status').read().splitlines() if ':\t' in l)
                comm = open(f'/proc/{pid}/comm').read().strip()
                out[(pid, int(t))] = (f'{comm}/{d["Name"].strip()}', int(d['voluntary_ctxt_switches']) + int(d['nonvoluntary_ctxt_switches']))
        except (OSError, KeyError): pass
    return out
def report(label, s, secs=30):
    a = snap(s); time.sleep(secs); b = snap(s)
    agg = collections.Counter()
    for k, (n, v) in b.items(): agg[n] += v - a.get(k, (n, 0))[1]
    print(f'--- {label}: total {sum(agg.values())/secs:.1f}/s', flush=True)
    for k, v in agg.most_common(12): print(f'  {v/secs:6.1f}/s  {k}', flush=True)
s = pb.Session(os.path.abspath(sys.argv[1]), 'tools', [], '^Arcade Tools$')
try:
    s.install()
    ms, w = s.time_to_window(); time.sleep(5); report('cold open', s); s.close(w); s.quit()
    s.start('--background'); time.sleep(20); report('background', s, 15)
    ms, w = s.time_to_window(); time.sleep(5); report('open from background', s)
    s.close(w); time.sleep(20); ms, w = s.time_to_window(); time.sleep(5); report('reopen (warm)', s)
    s.close(w); s.quit()
finally:
    s.cleanup()
