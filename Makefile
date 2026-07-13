PYTHON ?= python3

.PHONY: test run

test:
	$(PYTHON) -m pytest -q

run:
	$(PYTHON) volume_limiter.py
