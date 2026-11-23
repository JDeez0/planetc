# One command interface for {{APP}}.
# Machine-specific commands (build, screenshot) go in local.mk, which is ignored.
-include local.mk

SHELL   := bash
CHECK   ?= bash scripts/check.sh
TOKENS  ?= python3 scripts/gen-tokens.py design/tokens.json --swift App --html design/preview.html
BUILD   ?=
SHOT    ?=
G       ?=

.DEFAULT_GOAL := help
.PHONY: help check fast tokens preview build shot gate status metrics day0 ci install-hooks

help:  ## List targets
	-@printf 'targets:\n'
	-@sed -n 's/^\([a-z0-9-]*\):.*## /\1 — /p' Makefile
	-@printf '\nSet BUILD and SHOT in local.mk for this machine.\n'

check:  ## Docs and tests integrity
	$(CHECK)

fast:  ## Docs only (pre-commit hook)
	$(CHECK) --fast

tokens:  ## Regenerate theme, type, and preview from design/tokens.json
	$(TOKENS)

preview: tokens  ## Alias for tokens
	@printf 'preview: design/preview.html\n'

build:  ## Build on the target machine
	@test -n "$(BUILD)" || { printf 'FAIL: set BUILD in local.mk\n'; exit 1; }
	$(BUILD)

shot:  ## Capture a proof screenshot into .proof/
	@test -n "$(SHOT)" || { printf 'FAIL: set SHOT in local.mk\n'; exit 1; }
	$(SHOT)

gate:  ## Prove a gate: make gate G=P2
	@test -n "$(G)" || { printf 'usage: make gate G=P2\n'; exit 1; }
	$(CHECK) --gate "$(G)"

status:  ## Five-line handoff
	bash scripts/status.sh

metrics:  ## Process counts for the retro
	bash scripts/metrics.sh

day0:  ## First-run check plus tokens
	$(CHECK) && $(TOKENS)

ci: check  ## Checks, tests, and a build when BUILD is set
	@$(if $(BUILD),$(BUILD),printf 'ci: no BUILD set; checks and tests only\n')

install-hooks:  ## Install the pre-commit check
	bash scripts/install-hooks.sh
