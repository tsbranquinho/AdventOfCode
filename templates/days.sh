#!/usr/bin/env bash
set -euo pipefail

for day in {1..25}; do
    mkdir -p -- "$day/input" "$day/c++" "$day/python"
    for part in part1 part2; do
        mkdir -p -- "$day/exampleInput/$part" "$day/exampleOutput/$part"
    done
done
