# The kit's example cartridge, and the pattern for a real one.
# `make` builds it; `make test` checks it in the cycle-exact 6507.
# A real cartridge keeps a copy of the kit in kit/ (see ../tools/vendor.py)
# and sets KIT := kit.

NAME     := example
KIT      ?= ..
ROM      := build/$(NAME).bin
GEN      := build/gen
DASM_INC := $(shell dirname $$(dirname $$(readlink -f $$(which dasm))))/machines/atari2600
PY       := python3
SRC      := $(wildcard src/*.asm src/*.inc src/rooms/*.inc $(KIT)/src/*.inc)
TABLES   := $(GEN)/font.inc $(GEN)/dither.inc $(GEN)/squares.inc
SLICES   := 16

all: $(ROM)

$(GEN)/font.inc: $(KIT)/tools/make_font.py
	@mkdir -p $(GEN)
	$(PY) $(KIT)/tools/make_font.py $@
$(GEN)/dither.inc: $(KIT)/tools/make_dither.py
	@mkdir -p $(GEN)
	$(PY) $(KIT)/tools/make_dither.py $@
$(GEN)/squares.inc: $(KIT)/tools/make_squares.py
	@mkdir -p $(GEN)
	$(PY) $(KIT)/tools/make_squares.py $@

# The ROM must be exactly SLICES x 2K.
$(ROM): $(SRC) $(TABLES)
	dasm src/main.asm $(DFLAGS) -Isrc -I$(KIT)/src -I$(GEN) -I$(DASM_INC) -f3 -v0 -o$@ -lbuild/$(NAME).lst -sbuild/$(NAME).sym
	@size=$$(wc -c < $@); want=$$(( $(SLICES) * 2048 )); if [ $$size -ne $$want ]; then echo "FAIL: ROM is $$size bytes, not $$want"; exit 1; fi

test: $(ROM)
	$(PY) tests/test_example.py

# The same cartridge with its table of rooms in the menu's slice, out of the
# fixed slice, and without MulSA: KIT.md, "Room for more rooms".
test-roomtab:
	rm -f $(ROM)
	$(MAKE) test DFLAGS="-DROOMTAB_SLICE=0 -DKIT_NO_MULSA"
	rm -f $(ROM)

# The same cartridge with the scanline picture, which does not flicker:
# KIT.md, "Scanlines, not flicker". Its test, then its screen against the
# flicker kernel's, dot for dot.
test-scanlines:
	rm -f $(ROM)
	$(MAKE) test DFLAGS=-DKIT_SCANLINES
	cp $(ROM) build/scanlines.bin
	rm -f $(ROM)
	$(MAKE) $(ROM)
	$(PY) tests/test_scanlines.py $(ROM) build/scanlines.bin

# Both kernels, chosen while it runs by the variable flicker: the example's
# test, the switch itself, and its screens (scanlines at power on) against
# the flicker build's.
test-display-switch:
	rm -f $(ROM)
	$(MAKE) test DFLAGS=-DKIT_DISPLAY_SWITCH
	$(PY) tests/test_switch.py
	cp $(ROM) build/switch.bin
	rm -f $(ROM)
	$(MAKE) $(ROM)
	$(PY) tests/test_scanlines.py $(ROM) build/switch.bin

# The same cartridge without the multiply and the shaded squares, which it
# does not use: KIT.md, "Room for more rooms".
test-lean:
	rm -f $(ROM)
	$(MAKE) test DFLAGS="-DKIT_NO_MULTIPLY -DKIT_NO_CELLS"
	rm -f $(ROM)

# The same cartridge opening on a map, not the menu: KIT.md, "Opening on a
# map". Its tables and picture come from src/map_spec.py; the test walks it
# beside the kit's model.
test-map:
	rm -f $(ROM)
	@mkdir -p $(GEN)
	$(PY) src/map_spec.py $(GEN)
	$(MAKE) $(ROM) DFLAGS="-DKIT_MAP -DKIT_DISPLAY_SWITCH -DROOMTAB_SLICE=0"
	$(PY) tests/test_map.py
	rm -f $(ROM)

.PHONY: all test test-roomtab test-scanlines test-display-switch test-lean test-map
