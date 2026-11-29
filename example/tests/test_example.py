"""Check the kit's example cartridge in the cycle-exact 6507.

    python3 tests/test_example.py        (from the example folder, after make)

It is also the kit's own test: the menu, a help page, the cursor, dots,
text, clearing, SELECT, and a room with a kernel of its own.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
KIT = os.environ.get("KIT") or os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(KIT, "tools"))
from labtest import Lab, report     # noqa: E402
from make_font import G             # noqa: E402

COLUBK = 0x09


def main():
    lab = Lab(os.path.join(ROOT, "build", "example.bin"), os.path.join(ROOT, "build", "example.sym"))
    r = []
    lab.frames(40)
    r.append((lab.text(0, G) == "    LAB KIT EXAMPLE     ", f"the menu's title: {lab.text(0, G)!r}"))
    r.append((lab.text(24, G).startswith("> HELLO") and lab.text(32, G).startswith("  BARS"),
              f"the first page, the first entry chosen: {lab.text(24, G).rstrip()!r}, {lab.text(32, G).rstrip()!r}"))
    r.append((lab.text(8, G) == "UP OR DOWN   PAGE 1 OF 2", f"the hint and the page: {lab.text(8, G)!r}"))
    lab.press("D")
    lab.frames(20)
    r.append((lab.text(24, G).startswith("  HELLO") and lab.text(32, G).startswith("> BARS"), "down moves the mark to the second"))
    for _ in range(3):
        lab.press("D")
    lab.frames(30)
    r.append((lab.z("msel") == 4 and lab.text(8, G) == "UP OR DOWN   PAGE 2 OF 2"
              and lab.text(24, G).startswith("> HELLO ON PAGE TWO") and lab.text(32, G).startswith("  BARS ON PAGE TWO")
              and lab.text(40, G).strip() == "" and lab.text(48, G).strip() == "",
              f"down past the fourth turns the page: {lab.text(8, G)!r}, {lab.text(24, G).rstrip()!r}, and two blank lines"))
    lab.press("D"); lab.press("D")
    lab.frames(30)
    r.append((lab.z("msel") == 0 and lab.text(8, G) == "UP OR DOWN   PAGE 1 OF 2" and lab.text(24, G).startswith("> HELLO  "),
              "and past the last goes round to the first, on page 1"))
    lab.press("U")
    lab.frames(30)
    r.append((lab.z("msel") == 5 and lab.text(32, G).startswith("> BARS ON PAGE TWO"), "up from the first goes to the last"))
    lab.press("D")
    lab.frames(30)

    lab.press(fire=True)                    # into Hello: its help page
    lab.frames(40)
    r.append((lab.z("room") == 1 and lab.text(0, G) == "         HELLO          " and lab.text(72, G).startswith("FIRE TO START"),
              f"fire opens Hello's help page: {lab.text(0, G).strip()!r} ... {lab.text(72, G).strip()!r}"))
    lab.press(fire=True)                    # into the room
    lab.frames(30)
    top = {p for p in lab.picture() if p[1] < 64}
    r.append((not top and lab.z("cur") == 79 - 32, f"the room: a clear picture, the cursor on row 32 ({len(top)} dots lit)"))
    lab.press(fire=True)
    for _ in range(5):
        lab.frame("R")
    lab.press(fire=True)
    lab.frames(10)
    top = {p for p in lab.picture() if p[1] < 64}
    r.append((top == {(48, 32), (53, 32)}, f"fire, five frames right, fire: dots at {sorted(top)}"))
    r.append((lab.text(64, G).startswith("DOTS  02"), f"the count: {lab.text(64, G).rstrip()!r}"))
    lab.press(reset=True)
    lab.frames(30)
    top = {p for p in lab.picture() if p[1] < 64}
    r.append((not top and lab.text(64, G).startswith("DOTS  00"), "RESET clears the dots and the count"))
    lab.press(select=True)
    lab.frames(40)
    r.append((lab.z("room") == 0 and lab.text(0, G) == "    LAB KIT EXAMPLE     ", "SELECT goes back to the menu"))

    lab.press("D")                          # into Bars: a kernel of its own
    lab.press(fire=True)
    lab.frames(30)
    seen = []
    lab.m.on_tia = lambda line, landing, reg, value, pc: seen.append((line, value)) if reg == COLUBK else None
    start = lab.m.line()
    lab.frame()
    lab.m.on_tia = None
    colours = [v for _, v in seen]
    lines = [l - start for l, _ in seen]
    spans = [b - a for a, b in zip(lines, lines[1:])]
    r.append((lab.z("room") == 2 and colours == [0x44, 0x36, 0x28, 0x1A, 0xC8, 0xA6, 0x84, 0x62, 0],
              f"Bars draws its own top: background colours {[hex(c) for c in colours]}"))
    r.append((spans == [16] * 7 + [15], f"eight bands over 127 lines, then the kit's lines: {spans}"))
    r.append((lab.text(72, G) == "A KERNEL OF ITS OWN     ", f"and the kit draws the text under them: {lab.text(72, G).rstrip()!r}"))
    lab.press(select=True)
    lab.frames(40)
    r.append((lab.z("room") == 0, "SELECT goes back to the menu from there too"))

    lab.finish(r)
    report(r)


if __name__ == "__main__":
    main()
