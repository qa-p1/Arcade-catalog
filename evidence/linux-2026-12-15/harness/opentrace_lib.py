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
