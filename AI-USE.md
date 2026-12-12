# How AI was used to make the Atari lab kit

Some people in the Atari 2600 scene would rather not use tools made with AI, or build on them. This page is here so they can decide with the facts in front of them.

## What generative AI models did

- Wrote the kit's 6507 assembly in [`src/`](src/): the frame, the 96 by 80 picture, text, dots, the cursor, help pages, the menu, the map and the multiply.
- Wrote the Python tools in [`tools/`](tools/): the cycle-exact 6507 with the 3E cartridge (`vcs.py`), the test driver (`labtest.py`), the frame-by-frame runner, the map's model and its test, the table generators, `vendor.py` and the browser player's check.
- Wrote the tests in [`tests/`](tests/) and the example cartridge in [`example/`](example/) with its tests.
- Wrote the documents: [`KIT.md`](KIT.md), [`CHANGES.md`](CHANGES.md), the README and [`tests/3e/HARDWARE.md`](tests/3e/HARDWARE.md).
- Wrote the browser player's page in [`templates/play/`](templates/play/). The emulator beside it is not theirs (see below).

The 96 by 80 picture, its cursor and the 6507 model were first written for [B3/S23](https://github.com/retroverse-studios/b3s23), and the rest was lifted out of [Hands-on AI Lab](https://hands-on-ai.retroverse.studio/). Both were made the same way, with generative AI models.

## What I did

I set the direction and decide what goes into the kit. I check the kit by playing the cartridges built on it. I do not review the code line by line; the automated checks below do that job. I am a long-time watcher of the scene, not a 2600 expert.

## What AI did not make

- The [dasm](https://dasm-assembler.github.io/) assembler, which builds every ROM here.
- Stellerator, the emulator in `templates/play/`, from the 6502.ts project by Christian Speckner and contributors. It is release 1.1.2, unchanged, under its own licence: [`templates/play/LICENSE-stellerator.md`](templates/play/LICENSE-stellerator.md).
- Gopher2600, the second emulator the 3E tests run in.
- The 3E cartridge format, and the 2600 itself. The kit uses them. It did not invent them.

## How the work is checked

I have played the cartridges built on the kit in Stella, in the browser, and from a Harmony cartridge on a real Atari 2600, at each stage as they were built. I also have an UnoCart and a Wi-Fi cartridge, and will test on those next. `tests/3e/HARDWARE.md` says how to run the kit's own 3E test on a console.

`make test` runs all of this:

- The multiply routines are called in the kit's own 6507 model and each product is compared with Python's.
- The example cartridge is driven by joystick in that model: the menu, a help page, the cursor, dots, text, SELECT, and a room with a kernel of its own. Every frame must be 262 TV lines.
- The example is built and tested six ways: plain, with its table of rooms moved, with the scanline picture, with both kernels and a switch between them, without the multiply and shaded squares, and opening on a map.
- The scanline picture is compared with the flicker picture dot for dot. The map is walked beside its Python model, and every dot and both lines of text are compared after each push.
- The 3E format is tested in two emulators, at five ROM sizes from 32K to 480K. One ROM is built wrong on purpose and must fail, to show the test can fail.

The 6507 model that most of these tests run in was itself written by generative AI models. The 3E tests and the picture comparison run in emulators written by people. Mistakes may remain. If you find one, please [open an issue](https://github.com/retroverse-studios/atari-lab-kit/issues) or send a pull request.

## The project history

Every commit so far carries a co-author line that names the model which helped. The kit was lifted out of an earlier project, so its git history does not show how each part was first written. Treat the whole of the Atari lab kit as made with AI help.
