import sys
from inputReader import inputReader


def part1(lines):
    total = 0
    for line in lines:
        for number in range(1, len(line) + 1):
            colors = [None] * number
            
            for i, color in enumerate(line):
                if color == "?":
                    continue
                
                group = i % number
                
                if colors[group] is None:
                    colors[group] = color
                elif colors[group] != color:
                    break # Doesn't match this length
            else:
                total += number
                break
    return total
    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()