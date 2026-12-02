import sys
from inputReader import inputReader

PATH = "roygbv"
COLORS = {
    "r" : 0,
    "o" : 1,
    "y" : 2,
    "g" : 3,
    "b" : 4,
    "v" : 5
}

def sortPositions(line):
    counted = {}
    for color in line:
        if color not in counted:
            counted[color] = 1
        else:
            counted[color] += 1
    
    newPath = ""
    for color in ("r", "v", "b", "g", "y", "o"):
        while color in counted:
            newPath += color
            counted[color] -= 1
            if counted[color] == 0:
                counted.pop(color)
    return newPath

def part1(lines):
    newPath = sortPositions(lines[0])
    steps = 0
    position = "r"
    for color in newPath:
        taken = (COLORS[color] - COLORS[position]) % 6
        COLORS[position] += 6
        position = color
        if taken == 0:
            taken = 6
        steps += taken
    return steps
    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()