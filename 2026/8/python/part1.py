import sys
from inputReader import inputReader
from itertools import product

def parse_input(lines):
    #lines[0] has the seed
    #lines[1] has the start, considering start is the Nth letter
    #lines[2] has the length
    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[1])
    length = int(lines[2].split(": ")[1])
    return seed, start, length

def part1(lines):
    seed, start, length = parse_input(lines)
    step = 1
    while len(seed) < start + length:
        substart = step - 1
        substring = seed[substart : substart + step]
        seed += substring[ : : -1]
        step += 1
    return seed[start - 1 : start + length - 1]

def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()