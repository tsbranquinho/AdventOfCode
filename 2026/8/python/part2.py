import sys
from inputReader import inputReader
from math import isqrt

def parse_input(lines):
    #lines[0] has the seed
    #lines[1] has the start, considering start is the Nth letter
    #lines[2] has the length
    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[1])
    length = int(lines[2].split(": ")[1])
    return seed, start + 100000000000000, length

def letter_at(seed, position):
    seed_length = len(seed)

    while position > seed_length:
        distance = position - seed_length

        step = (1 + isqrt(8 * distance - 7)) // 2

        block_end = seed_length + step * (step + 1) // 2
        position = step + (block_end - position)

    return seed[position - 1]


def part2(lines):
    seed, start, length = parse_input(lines)
    return "".join(
        letter_at(seed, position)
        for position in range(start, start + length)
    )

def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part2(lines))

if __name__ == "__main__":
    main()