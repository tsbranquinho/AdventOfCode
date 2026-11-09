import sys
from inputReader import inputReader

actions = {
    "turn on": 1,
    "toggle": 2,
    "turn off": -1
}

def readAction(line):
    if line[0:4] == "turn":
        if line[5:7] == "on":
            return line[8:], "turn on"
        else:
            return line[9:], "turn off"
    else:
        return line[7:], "toggle"
    
def readCoordinates(line):
    newline = line.split(" ")
    left = newline[0]
    right = newline[2]
    newleft = left.split(",")
    newright = right.split(",")
    return [(int(newleft[0]), int(newleft[1])), (int(newright[0]), int(newright[1]))]


def part1(lines):
    grid = [[0] * 1000 for _ in range(1000)]
    for line in lines:
        newline, action = readAction(line)
        coordinates = readCoordinates(newline)
        for i in range(coordinates[0][0], coordinates[1][0] + 1):
            for j in range(coordinates[0][1], coordinates[1][1] + 1):
                grid[i][j] += actions[action]
                if grid[i][j] < 0:
                    grid[i][j] = 0
    
    count = 0
    for i in grid:
        for j in i:
            count += j
    return count

def main():
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")

    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()