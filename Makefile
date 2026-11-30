# The lab kit. `make test` checks the kit by itself: its multiply, its example
# cartridge (also with its rooms' table moved, with scanlines, and with both
# kernels and a switch), and the 3E
# cartridge format in two emulators.

PY := python3

test:
	$(PY) tests/test_mul.py
	$(MAKE) -C example test
	$(MAKE) -C example test-roomtab
	$(MAKE) -C example test-scanlines
	$(MAKE) -C example test-display-switch
	sh tests/3e/run.sh

.PHONY: test
