# Atari lab kit

The framework under [Hands-on AI Lab](https://hands-on-ai.retroverse.studio/), lifted out so that other cartridges can be built on it. A lab cartridge is a menu and a set of rooms for the Atari 2600, each room one idea you can play with. The kit gives a room a picture of 96 by 80 dots, text, a cursor, the joystick, a clock that keeps every frame at 262 lines, and a way to be tested against a Python model of itself.

No processor in the cartridge: the console's 6507 does every sum. The cartridge is the 3E format, ROM in 2K slices with up to 32K of RAM.

**Status, 2026-11-29:** lifted out of Hands-on AI Lab at its build 0.4, with one addition: a room may bring a kernel of its own. Two cartridges use it: Hands-on AI Lab, and Hands-on Security Lab, which is starting.

## Read

- **`KIT.md`**: the manual. What a cartridge provides, what a room is, every routine, how to test, how to change the kit.
- **`example/`**: a whole cartridge in about 300 lines, with its test. Copy it to start a new one.
- **`CHANGES.md`**: what changed, and what a cartridge must do about it.

## Layout

| Path | What |
|---|---|
| `src/` | `kit_defs.inc` (constants, shared variables), `kit_fixed.inc` (the fixed 2K: the frame, the picture, text, dots, the cursor, help pages), `kit_macros.inc`, `kit_menu.inc`, `kit_map.inc` (a map to open on, in place of the menu), `mul.inc` |
| `tools/` | `vcs.py`, a cycle-exact 6507 with the 3E cartridge; `labtest.py`, for driving a cartridge in tests; `run_rom.py`, a frame-by-frame runner and profiler; `map_model.py` and `maptest.py`, the map's model, table writer and test; table generators; `vendor.py`, which copies the kit into a cartridge; `check_page.py`, for the browser player |
| `tests/` | The multiply, and the 3E format in two emulators |
| `example/` | The example cartridge |
| `templates/play/` | The browser player: a page with the controls beside the picture, and Stellerator, from 6502.ts, by Christian Speckner, under its own licence |

## Check it

Needs dasm and Python 3 with Pillow; for the format tests, Node with the atari-2600 checker and Gopher2600.

```
make test
```

## Credits

The 96 by 80 picture, its cursor and the 6507 model come from [B3/S23](https://github.com/retroverse-studios/b3s23), Conway's Game of Life for the 2600. Michael Borck sets the direction and decides. The code and documents were written with Claude, an AI model made by Anthropic, working in Claude Code, and are checked by the tests beside them. MIT licence.
