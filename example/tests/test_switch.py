"""Check KIT_DISPLAY_SWITCH: the variable flicker chooses the kernel each frame.

    python3 tests/test_switch.py        (from the example folder, after
                                         make DFLAGS=-DKIT_DISPLAY_SWITCH)

In Hello, with the cursor and a dot showing, it sets flicker to 1, then 0,
then 1 again, a few frames each, and watches the TIA: the scanline kernel
strobes HMOVE twice on every row (160 a frame, and one more to place the
sprites), the flicker kernel only to place the sprites, from the even and
the odd place in turn. Every frame must still be 262 lines. The screens of
the scanline state are checked dot for dot by test_scanlines.py.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
KIT = os.environ.get("KIT") or os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(KIT, "tools"))
from labtest import Lab, report     # noqa: E402

HMOVE, HMP0 = 0x2A, 0x20


def main():
    lab = Lab(os.path.join(ROOT, "build", "example.bin"), os.path.join(ROOT, "build", "example.sym"))
    r = []
    lab.frames(40)
    lab.press(fire=True)                    # Hello's help page
    lab.frames(40)
    lab.press(fire=True)                    # Hello
    lab.frames(30)
    lab.press(fire=True)                    # a dot under the cursor
    lab.frames(10)
    r.append((lab.z("flicker") == 0, "flicker is 0 at power on: scanlines"))
    flick = lab.sym["flicker"] & 0x7F
    for want in (1, 0, 1, 0):
        lab.m.ram[flick] = want
        lab.frame()                         # the frame the change starts in
        strobes, places = [], []
        for _ in range(4):
            seen = []
            lab.m.on_tia = lambda line, landing, reg, value, pc: seen.append((reg, value))
            lab.frame()
            lab.m.on_tia = None
            strobes.append(sum(1 for reg, _ in seen if reg == HMOVE))
            places.append(next((v for reg, v in seen if reg == HMP0), None))
        if want:
            ok = strobes == [1] * 4 and sorted(set(places)) == [0x40, 0xC0] and places[0] != places[1]
            r.append((ok, f"flicker 1: one HMOVE a frame {strobes}, the place switching {[hex(p) for p in places]}"))
        else:
            ok = strobes == [161] * 4 and set(places) == {0x40}
            r.append((ok, f"flicker 0: 161 HMOVEs a frame {strobes}, always the even place {[hex(p) for p in places]}"))
    lab.finish(r)
    report(r)


if __name__ == "__main__":
    main()
