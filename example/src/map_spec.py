"""The example's map (make test-map): two regions, a room each.

    python3 src/map_spec.py OUT_FOLDER [preview.png]

writes map_tables.inc and map_pic.inc there. A real cartridge's map is the
same: a picture, its regions, its huts and its boxes, given to the kit's
model as a Spec (KIT.md, "Opening on a map").
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.environ.get("KIT") or os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(KIT, "tools"))
import map_model as mm              # noqa: E402

NAMES = {1: "HELLO", 2: "BARS"}


def build():
    art = set()
    for (x0, y0, x1, y1), label in (((6, 6, 34, 26), "WORDS"), ((50, 6, 78, 26), "PICTURES")):
        for x in range(x0, x1 + 1):                 # a field: its edge, and dots inside
            for y in range(y0, y1 + 1):
                if x in (x0, x1) or y in (y0, y1) or (x + y) % 4 == 0:
                    art.add((x, y))
        mm.text(art, label, (x0 + x1) // 2 - 2 * len(label) + 1, y1 + 2)
    huts = {1: (20, 16), 2: (64, 16)}
    for x, y in huts.values():
        mm.clear(art, x - 2, y - 2, x + 2, y + 2)
        art |= mm.ring(x, y)
    for x in range(70, 90):                         # every room: a long hut
        art.add((x, 50))
        art.add((x, 58))
    mm.text(art, "?", 30, 50)                       # somewhere new
    mm.text(art, "TV", 8, 50)                       # the picture
    return art, huts


ART, HUTS = build()
SPEC = mm.Spec(
    title="LAB KIT EXAMPLE",
    names=NAMES,
    regions=[("WORDS", [1]), ("PICTURES", [2])],
    art=ART, huts=HUTS,
    boxes=[(5, 5, 35, 33), (49, 5, 79, 33), (66, 46, 94, 62), (26, 46, 40, 58), (4, 46, 18, 58)],
    start=(80, 54),
    walker=[(0, 0), (-1, 1), (0, 1), (1, 1), (-1, 2), (1, 2)],
    limits=(1, 94, 1, 61),
    places=(("EVERY ROOM", "FIRE: THE LIST, A TO Z"), ("SOMEWHERE NEW", "FIRE: A ROOM NOT SEEN"),
            ("THE PICTURE", ("SCANLINES. FIRE: FLICKER", "FLICKER. FIRE: SCANLINES"))),
)

if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    mm.write(SPEC, os.path.join(out, "map_tables.inc"), os.path.join(out, "map_pic.inc"), "example/src/map_spec.py")
    if len(sys.argv) > 2:
        mm.preview(sys.argv[2], mm.Map(SPEC).picture())
