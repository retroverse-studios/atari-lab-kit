# The lab kit. `make test` checks the kit by itself: its multiply, its example
# cartridge (also with its rooms' table moved, with scanlines, with both
# kernels and a switch, and without the multiply and shaded squares), and the 3E
# cartridge format in two emulators.

PY := python3

test:
	$(PY) tests/test_mul.py
	$(MAKE) -C example test
	$(MAKE) -C example test-roomtab
	$(MAKE) -C example test-scanlines
	$(MAKE) -C example test-display-switch
	$(MAKE) -C example test-lean
	sh tests/3e/run.sh

.PHONY: test
