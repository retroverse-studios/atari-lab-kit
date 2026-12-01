"""Check the kit's map (src/kit_map.inc) in the cycle-exact 6507: the
example opening on a map of two regions (make test-map).

    python3 tests/test_map.py        (from the example folder)

The map is walked beside the kit's model, tools/map_model.py, by
tools/maptest.py: every place, every list, every room, the corners, RESET.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
KIT = os.environ.get("KIT") or os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(KIT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "src"))
from labtest import Lab, report     # noqa: E402
from maptest import MapTest         # noqa: E402
import map_spec                     # noqa: E402


def main():
    lab = Lab(os.path.join(ROOT, "build", "example.bin"), os.path.join(ROOT, "build", "example.sym"))
    t = MapTest(lab, map_spec.SPEC)
    try:
        t.tour()
    except Exception:
        print("stopped at frame", lab.n, "room", t.z("room"), "job", t.z("MJOB"), "screen", t.z("MSCREEN"),
              "walker", t.z("MAPX"), t.z("MAPY"), "model", t.m.screen, t.m.bx, t.m.by)
        raise
    lab.finish(t.results)
    report(t.results)


if __name__ == "__main__":
    main()
