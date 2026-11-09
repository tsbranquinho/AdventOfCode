import sys
from inputReader import inputReader

def part1(lines):
    count = 0
    for line in lines:
        for element in line:
            if element == "(":
                count += 1
            elif element == ")":
                count -= 1
    return count

def main():
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")

    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()