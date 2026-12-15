#!/usr/bin/env python3
"""setkey.py <app-id> <shortcut-id> <accelerator>: app.shortcuts.set on a running Arcade app; prints the reply."""
import json, os, socket, sys
app, sid, accel = sys.argv[1], sys.argv[2], sys.argv[3]
ep = json.load(open(f"{os.environ['XDG_RUNTIME_DIR']}/arcade/{app}.endpoint"))
s = socket.socket(socket.AF_UNIX); s.connect(ep["address"]); f = s.makefile("rwb")
def call(i, m, p):
    f.write((json.dumps({"v": 1, "id": i, "method": m, "params": p}) + "\n").encode()); f.flush()
    while True:
        r = json.loads(f.readline())
        if r.get("id") == i: return r
call(1, "hello", {"token": ep["token"], "client": {"id": "arcade.tools", "version": "1.4.0"}, "protocol": [1]})
print(json.dumps(call(2, "app.shortcuts.set", {"id": sid, "accelerator": accel})))
