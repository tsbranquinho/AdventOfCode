import sys
from inputReader import inputReader
from itertools import combinations

def countHashtags(lines):
    hashtags = {}
    for row in range(len(lines)):
        for col in range(len(lines[row])):
            if lines[row][col] == "#":
                hashtags[(row, col)] = True
    return hashtags

def part1(lines):
    hashtags = countHashtags(lines)
    squares = 0
    for row, col in hashtags:
        for size in range(1, len(lines) - row):
            if ((row, col + size) in hashtags and (row + size, col) in hashtags and (row + size, col + size) in hashtags):
                squares += 1
    return squares

    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()