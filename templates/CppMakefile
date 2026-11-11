CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra -O2
UTILS = ../../../utils
PART ?=
EXAMPLE ?=
CPPFLAGS += -I. -I$(UTILS)

ifneq ($(PART),)
ifeq ($(filter $(PART),1 2),)
$(error PART deve ser 1 ou 2)
endif
endif

ENTRIES := $(wildcard part1.cpp part2.cpp)
SOURCES := $(filter-out ./part1.cpp ./part2.cpp,$(shell find . $(UTILS) -type f -name '*.cpp' -not -path './.build/*'))
HEADERS := $(shell find . $(UTILS) -type f \( -name '*.h' -o -name '*.hpp' -o -name '*.hh' \))
TARGETS := $(patsubst %.cpp,.build/%,$(ENTRIES))
RUN_PART := $(if $(PART),$(PART),1)

.DEFAULT_GOAL := all
.PHONY: all run example clean

all: $(TARGETS)

.build/part%: part%.cpp $(SOURCES) $(HEADERS) Makefile
	@mkdir -p $(dir $@)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $< $(SOURCES) -o $@

run: .build/part$(RUN_PART)
	@./.build/part$(RUN_PART) ../input/input.txt

example: all
	@python3 $(UTILS)/runExamples.py --language cpp $(if $(PART),--part $(PART)) --example "$(EXAMPLE)"

clean:
	rm -f .build/part1 .build/part2
