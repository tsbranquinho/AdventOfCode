import sys
from inputReader import inputReader

def part2(lines):
    value = 0
    for line in lines:
        value -= len(line)
        value += 2
        for character in line:
            if character in ("\"", "\\"):
                value += 2
            else:
                value += 1
    return value
    
def main():
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")

    lines = inputReader(sys.argv[1])
    print(part2(lines))

if __name__ == "__main__":
    main()