#!/usr/bin/env python3
"""A persistent wlr virtual pointer for headless sway, over the raw Wayland wire protocol.

Reads commands from a FIFO, one per line:
  move X Y        absolute position on the 1600x1000 output
  click [left|right|middle]
  down / up       press or release the left button
  scroll N        vertical wheel steps (positive is down)
"""
import os
import socket
import struct
import sys
import time

W, H = 1600, 1000
BTN = {"left": 0x110, "right": 0x111, "middle": 0x112}


class Conn:
    def __init__(self):
        path = os.path.join(os.environ["XDG_RUNTIME_DIR"], os.environ["WAYLAND_DISPLAY"])
        self.s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.s.connect(path)
        self.next_id = 2
        self.buf = b""

    def new_id(self):
        i = self.next_id
        self.next_id += 1
        return i

    def send(self, obj, opcode, payload=b""):
        size = 8 + len(payload)
        self.s.sendall(struct.pack("<II", obj, (size << 16) | opcode) + payload)

    def read_events(self, until):
        events = []
        while True:
            while len(self.buf) >= 8:
                obj, so = struct.unpack("<II", self.buf[:8])
                size, op = so >> 16, so & 0xFFFF
                if len(self.buf) < size:
                    break
                events.append((obj, op, self.buf[8:size]))
                self.buf = self.buf[size:]
                if until(events[-1]):
                    return events
            self.buf += self.s.recv(65536)


def string(s):
    b = s.encode() + b"\0"
    return struct.pack("<I", len(b)) + b + b"\0" * (-len(b) % 4)


def parse_string(data, off):
    (n,) = struct.unpack_from("<I", data, off)
    s = data[off + 4 : off + 4 + n - 1].decode()
    return s, off + 4 + n + (-n % 4)


def main():
    fifo = sys.argv[1]
    c = Conn()
    registry = c.new_id()
    c.send(1, 1, struct.pack("<I", registry))  # wl_display.get_registry
    cb = c.new_id()
    c.send(1, 0, struct.pack("<I", cb))  # wl_display.sync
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
    name, ver = globals_["zwlr_virtual_pointer_manager_v1"]
    mgr = c.new_id()
    c.send(registry, 0, struct.pack("<I", name) + string("zwlr_virtual_pointer_manager_v1") + struct.pack("<II", min(ver, 1), mgr))
    vp = c.new_id()
    c.send(mgr, 0, struct.pack("<II", 0, vp))  # create_virtual_pointer(seat=null)

    t0 = time.monotonic()

    def ms():
        return int((time.monotonic() - t0) * 1000) & 0xFFFFFFFF

    def frame():
        c.send(vp, 4)

    def move(x, y):
        c.send(vp, 1, struct.pack("<IIIII", ms(), int(x), int(y), W, H))
        frame()

    def button(code, pressed):
        c.send(vp, 2, struct.pack("<III", ms(), code, 1 if pressed else 0))
        frame()

    if not os.path.exists(fifo):
        os.mkfifo(fifo)
    print("ready", flush=True)
    while True:
        with open(fifo) as f:
            for line in f:
                parts = line.split()
                if not parts:
                    continue
                cmd = parts[0]
                if cmd == "move":
                    move(float(parts[1]), float(parts[2]))
                elif cmd == "click":
                    code = BTN[parts[1] if len(parts) > 1 else "left"]
                    button(code, True)
                    time.sleep(0.05)
                    button(code, False)
                elif cmd == "down":
                    button(BTN["left"], True)
                elif cmd == "up":
                    button(BTN["left"], False)
                elif cmd == "scroll":
                    # axis(time, axis=0 vertical, value fixed 24.8)
                    c.send(vp, 3, struct.pack("<IIi", ms(), 0, int(float(parts[1]) * 15 * 256)))
                    frame()


if __name__ == "__main__":
    main()
