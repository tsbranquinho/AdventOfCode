import sys
from inputReader import inputReader

def findNumber(idx, line):
    negative = False
    if line[idx] == "-":
        idx += 1
        negative = True
    start = idx
    if line[idx] < "0" or line[idx] > "9":
        return None, idx + 1
    while idx < len(line) and line[idx] >= "0" and line[idx] <= "9":
        idx += 1
    if negative:
        return -(int(line[start:idx])), idx
    return int(line[start:idx]), idx


def part1(lines):
    value = 0
    for line in lines:
        idx = 0
        while idx < len(line):
            number, idx = findNumber(idx, line)
            if number != None:
                value += number
    return value
    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()