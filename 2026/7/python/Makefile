PYTHON = python3
UTILS = $(abspath ../../../utils)
PART ?=
EXAMPLE ?=
RUN_PART = $(if $(PART),$(PART),1)

ifneq ($(PART),)
ifeq ($(filter $(PART),1 2),)
$(error PART deve ser 1 ou 2)
endif
endif

.DEFAULT_GOAL := run
.PHONY: run example

run:
	@PYTHONPATH="$(UTILS):$$PYTHONPATH" $(PYTHON) part$(RUN_PART).py ../input/input.txt

example:
	@PYTHONPATH="$(UTILS):$$PYTHONPATH" $(PYTHON) $(UTILS)/runExamples.py --language python $(if $(PART),--part $(PART)) --example "$(EXAMPLE)"
