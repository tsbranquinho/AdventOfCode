import sys
from inputReader import inputReader

def part1(lines):
    value = 0
    for line in lines:
        idx = 0
        value += len(line)
        while idx < len(line):
            if line[idx] == "\"":
                idx += 1
                continue
            elif line[idx] == "\\":
                if idx + 1 < len(line):
                    if line[idx + 1] == "x":
                        idx += 4
                    else:
                        idx += 2
            else:
                idx += 1 
            value -= 1
                
    
    return value
    
def main():
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")

    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()