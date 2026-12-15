#!/usr/bin/env python3
"""A persistent virtual keyboard for headless sway with a standard US keymap and real evdev keycodes,
so apps that read physical keys (event.code in a webview) see what a real keyboard would send.

Reads commands from a FIFO, one per line:
  chord ctrl+alt+k     press the modifiers, tap the key, release
  key BackSpace        tap one key
Usage: vkbd.py FIFO KEYMAP.xkb
"""
import os
import socket
import struct
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vpointer import Conn, string, parse_string  # noqa: E402

KEYS = {c: k for c, k in zip("qwertyuiop", range(16, 26))}
KEYS.update({c: k for c, k in zip("asdfghjkl", range(30, 39))})
KEYS.update({c: k for c, k in zip("zxcvbnm", range(44, 51))})
KEYS.update({str(d): 2 + (d - 1) for d in range(1, 10)})
KEYS.update({"0": 11, "escape": 1, "backspace": 14, "tab": 15, "return": 28, "enter": 28, "space": 57,
             "delete": 111, "slash": 53, "minus": 12, "equal": 13, "comma": 51, "period": 52,
             "up": 103, "down": 108, "left": 105, "right": 106, "home": 102, "end": 107, "pause": 119, "insert": 110})
KEYS.update({f"f{i}": 58 + i for i in range(1, 11)})
KEYS.update({"f11": 87, "f12": 88})
# modifier: (evdev code, xkb mask in the compiled US keymap)
MODS = {"shift": (42, 0x01), "ctrl": (29, 0x04), "alt": (56, 0x08), "super": (125, 0x40), "logo": (125, 0x40)}


def main():
    fifo, keymap_path = sys.argv[1], sys.argv[2]
    keymap = open(keymap_path, "rb").read() + b"\0"
    c = Conn()
    registry = c.new_id()
    c.send(1, 1, struct.pack("<I", registry))
    cb = c.new_id()
    c.send(1, 0, struct.pack("<I", cb))
    globals_ = {}

    def done(e):
        obj, op, data = e
        if obj == registry and op == 0:
            (name,) = struct.unpack_from("<I", data, 0)
            iface, off = parse_string(data, 4)
            (ver,) = struct.unpack_from("<I", data, off)
            globals_[iface] = (name, ver)
        return obj == cb

    c.read_events(done)
    name, ver = globals_["wl_seat"]
    seat = c.new_id()
    c.send(registry, 0, struct.pack("<I", name) + string("wl_seat") + struct.pack("<II", 1, seat))
    name, ver = globals_["zwp_virtual_keyboard_manager_v1"]
    mgr = c.new_id()
    c.send(registry, 0, struct.pack("<I", name) + string("zwp_virtual_keyboard_manager_v1") + struct.pack("<II", 1, mgr))
    kb = c.new_id()
    c.send(mgr, 0, struct.pack("<II", seat, kb))  # create_virtual_keyboard(seat, id)

    fd = os.memfd_create("keymap")
    os.write(fd, keymap)
    # keymap(format=1 xkb_v1, fd, size): the fd travels as SCM_RIGHTS, not in the payload
    payload = struct.pack("<II", 1, len(keymap))
    size = 8 + len(payload)
    socket.send_fds(c.s, [struct.pack("<II", kb, (size << 16) | 0) + payload], [fd])
    os.close(fd)

    t0 = time.monotonic()

    def ms():
        return int((time.monotonic() - t0) * 1000) & 0xFFFFFFFF

    def key(code, pressed):
        c.send(kb, 1, struct.pack("<III", ms(), code, 1 if pressed else 0))

    def mods(mask):
        c.send(kb, 2, struct.pack("<IIII", mask, 0, 0, 0))

    mods(0)
    if not os.path.exists(fifo):
        os.mkfifo(fifo)
    print("ready", flush=True)
    while True:
        with open(fifo) as f:
            for line in f:
                parts = line.split()
                if len(parts) < 2:
                    continue
                if parts[0] == "chord":
                    *held, last = parts[1].lower().split("+")
                else:
                    held, last = [], parts[1].lower()
                if last not in KEYS or any(h not in MODS for h in held):
                    print(f"unknown: {line.strip()}", flush=True)
                    continue
                mask = 0
                for h in held:
                    code, bit = MODS[h]
                    key(code, True)
                    mask |= bit
                    mods(mask)
                    time.sleep(0.03)
                key(KEYS[last], True)
                time.sleep(0.08)
                key(KEYS[last], False)
                time.sleep(0.03)
                for h in reversed(held):
                    code, bit = MODS[h]
                    key(code, False)
                    mask &= ~bit
                    mods(mask)
                    time.sleep(0.02)


if __name__ == "__main__":
    main()
