# The lab kit. `make test` checks the kit by itself: its multiply, its example
# cartridge (also with its rooms' table moved, with scanlines, with both
# kernels and a switch, without the multiply and shaded squares, and opening on a map), and the 3E
# cartridge format in two emulators.

PY := python3

test:
	$(PY) tests/test_mul.py
	$(MAKE) -C example test
	$(MAKE) -C example test-roomtab
	$(MAKE) -C example test-scanlines
	$(MAKE) -C example test-display-switch
	$(MAKE) -C example test-lean
	$(MAKE) -C example test-map
	sh tests/3e/run.sh

.PHONY: test
