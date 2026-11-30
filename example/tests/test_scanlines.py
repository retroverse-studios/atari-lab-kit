"""Check the scanline kernel's picture against the flicker kernel's, dot for dot.

    python3 tests/test_scanlines.py build/example.bin build/scanlines.bin

Both ROMs are the example, built without and with KIT_SCANLINES, played the
same way in the atari-2600 skill's checker. At each screenshot, one
scanline frame must hold what two flicker frames hold together: in each
row of the picture, the even 8-dot strips on its top line and the odd ones
on its bottom line, nothing else, and the cursor (the ball) on both lines
of its row, in the same place, except where a dot is drawn over it. It
runs through the menu, Hello's help page, Hello with the cursor and two
dots, and Bars, which draws its own top (only the kit's rows are checked).
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

CHECK = Path.home() / ".claude/skills/atari-2600/scripts/check.mjs"
# name: (presses, frame to look at)
SCENES = {
    "menu": ([], 80),
    "help": (["fire@60"], 100),
    "hello": (["fire@60", "fire@110", "fire@160", "right@175", "fire@200"], 240),
    "bars": (["down@40", "fire@80", "fire@130"], 220),
}
FROM_ROW = {"bars": 64}              # Bars draws rows 0-63 itself, in colours; the kit only 64-79
X0, Y0 = 32, 16                      # the picture's left edge and first line, in TIA dots and lines


def run(rom, out, taps, f):
    """Play the ROM; return its timing line and the frames f and f + 1."""
    copy = os.path.join(out, "rom.bin")      # the checker saves its shots beside the ROM
    Path(copy).write_bytes(Path(rom).read_bytes())
    args = ["node", str(CHECK), copy, "--cart", "3E", "--frames", str(f + 5), "--shots", f"{f},{f + 1}"]
    for t in taps:
        args += ["--tap", t]
    res = subprocess.run(args, capture_output=True, text=True)
    timing = next((l for l in res.stdout.splitlines() if l.startswith("TIMING")), res.stdout + res.stderr)
    return timing, [Image.open(os.path.join(out, f"rom-f{n}.png")).convert("RGB") for n in (f, f + 1)]


def dot(im, x, line):
    """The colour of TIA dot x on scanline `line`; screenshots are 4 by 2 per dot."""
    return im.getpixel((4 * x + 1, 2 * line))


def lit(c):
    return c != (0, 0, 0)


def main(flick_rom, scan_rom):
    results = []
    for name, (taps, f) in SCENES.items():
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            _, (fa, fb) = run(flick_rom, a, taps, f)
            t_s, (s, _) = run(scan_rom, b, taps, f)
        results.append(("TIMING OK" in t_s, f"{name}: {t_s}"))
        first = Y0 + 2 * FROM_ROW.get(name, 0)   # above it, a room's own kernel: not the kit's to check
        lines = [l for l in range(212) if not Y0 <= l < first]
        # The picture's colour: the commonest lit one the kit drew. Anything
        # else lit is the cursor, which the players are drawn over.
        counts = {}
        for im in (fa, fb):
            for l in lines:
                for x in range(160):
                    c = dot(im, x, l)
                    if lit(c):
                        counts[c] = counts.get(c, 0) + 1
        ink = max(counts, key=counts.get)
        wrong, cursor = [], 0
        for l in lines:
            for x in range(160):
                got = dot(s, x, l)
                if X0 <= x < X0 + 96 and Y0 <= l < Y0 + 160:
                    row, half = divmod(l - Y0, 2)
                    seen = {dot(fa, x, Y0 + 2 * row), dot(fb, x, Y0 + 2 * row)}
                    ball = next((c for c in seen if lit(c) and c != ink), None)
                    if ink in seen and ((x - X0) // 8) & 1 == half:
                        want = ink              # the dot, on its strip's line
                    else:
                        want = ball or (0, 0, 0)
                    cursor += want == ball and ball is not None
                else:                           # outside the picture: as either flicker frame has it
                    want = dot(fa, x, l) if lit(dot(fa, x, l)) else dot(fb, x, l)
                if got != want:
                    wrong.append((x, l, got, want))
        results.append((not wrong, f"{name}: every dot as the flicker frames say ({len(wrong)} wrong, first {wrong[:3]}),"
                                   f" the cursor at {cursor} of them"))
    for ok, what in results:
        print(f"  {'ok  ' if ok else 'FAIL'}  {what}")
    good = all(ok for ok, _ in results)
    print("ALL PASS" if good else "FAILED")
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main(*sys.argv[1:3])
