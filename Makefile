UV := $(shell command -v uv 2>/dev/null || echo "$(HOME)/.local/bin/uv")
PYTHON := python3

# Cross - platform defaults (used on machine with or without goinfre)
VENV := .venv

# Override with goinfre paths on 42 campus machines
ifneq ($(wildcard /goinfre/.),)
VENV := /goinfre/$(USER)/pm-venv
endif

export UV_PROJECT_ENVIRONMENT := $(VENV)

.PHONY: install run debug clean fclean lint lint-strict purge

install: 
	@if [ ! -x "$(UV)" ]; then \
		echo "uv not found. Installing uv..."; \
		curl -LsSf https://astral.sh/uv/install.sh | sh; \
	fi
	@if [ ! -x "$(UV)" ]; then \
		echo "Error: uv installation failed."; \
		exit 1; \
	fi
	$(UV) sync
	@echo "Virtual environment ready: $(VENV)"
	@echo "Run: source $(VENV)/bin/activate"

ARGS ?= config.json
@echo "Run: source $(VENV)/bin/activate"

run: install
	$(UV) run $(PYTHON) pac-man.py $(ARGS)

debug: install
	$(UV) run $(PYTHON) -m pdb pac-man.py $(ARGS)

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -name "*.pyc" -delete

fclean: clean
	rm -rf $(VENV)

lint: install
	$(UV) run flake8 . --exclude=.venv,venv
	$(UV) run mypy src \
		--warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs

lint-strict: install
	$(UV) run flake8 . --exclude=.venv,venv
	$(UV) run mypy src --strict