PYTHON = python3
EXPR ?= 3 0 4 ~ 2 ~

.PHONY: run test cov clean
run:
	$(PYTHON) main.py "$(EXPR)"

test:
	pytest

cov:
	pytest --cov=main --cov-report=term-missing

clean:
	rm -rf __pycache__ .pytest_cache .coverage