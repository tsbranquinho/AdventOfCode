import sys
from inputReader import inputReader

def part2(lines):
    count = 0
    for line in lines:
        for element in range(len(line)):
            if line[element] == "(":
                count += 1
            elif line[element] == ")":
                count -= 1
            if count == -1:
                return element + 1
    return count

def main():
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")

    lines = inputReader(sys.argv[1])
    print(part2(lines))

if __name__ == "__main__":
    main()