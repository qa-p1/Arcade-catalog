#!/usr/bin/env python3
"""threadwake.py PID SECONDS: context switches per second per thread name over the whole process tree."""
import os, sys, time, collections
def tree(root):
    pids, todo = [], [root]
    while todo:
        p = todo.pop(); pids.append(p)
        try:
            for t in os.listdir(f'/proc/{p}/task'):
                try: todo += [int(c) for c in open(f'/proc/{p}/task/{t}/children').read().split()]
                except OSError: pass
        except OSError: pass
    return pids
def sample(root):
    out = {}
    for p in tree(root):
        try:
            for t in os.listdir(f'/proc/{p}/task'):
                try:
                    st = open(f'/proc/{p}/task/{t}/status').read().splitlines()
                    d = dict(l.split(':\t', 1) for l in st if ':\t' in l)
                    out[(p, int(t))] = (d['Name'].strip(), int(d['voluntary_ctxt_switches']) + int(d['nonvoluntary_ctxt_switches']))
                except (OSError, KeyError): pass
        except OSError: pass
    return out
root, secs = int(sys.argv[1]), float(sys.argv[2])
a = sample(root); time.sleep(secs); b = sample(root)
agg = collections.Counter()
for k, (name, n) in b.items():
    agg[f'{k[0]}:{name}'] += n - a.get(k, (name, 0))[1]
tot = sum(agg.values())
print(f'total {tot/secs:.1f}/s')
for k, v in agg.most_common(15): print(f'{v/secs:7.1f}/s  {k}')
