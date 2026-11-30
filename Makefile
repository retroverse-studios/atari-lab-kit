# The lab kit. `make test` checks the kit by itself: its multiply, its example
# cartridge (also with its rooms' table moved, and with scanlines), and the 3E
# cartridge format in two emulators.

PY := python3

test:
	$(PY) tests/test_mul.py
	$(MAKE) -C example test
	$(MAKE) -C example test-roomtab
	$(MAKE) -C example test-scanlines
	sh tests/3e/run.sh

.PHONY: test
