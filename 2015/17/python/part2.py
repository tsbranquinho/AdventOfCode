import sys
from inputReader import inputReader

checker = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1
}

def parseInput(lines):
    auntsSue = []
    for line in lines:
        line = line.replace(":", "")
        line = line.replace(",", "")
        line = line.split(" ")
        aunt = {}
        for i in range(2, len(line), 2):
            aunt[line[i]] = int(line[i+1])
        auntsSue.append(aunt)
    return auntsSue
        
        
def part2(lines):
    aunts = parseInput(lines)
    possibilities = []
    for idx in range(len(aunts)):
        aunt = aunts[idx]
        possible = True
        for characteristic in aunt:
            if characteristic in ("cats", "trees"):
                if aunt[characteristic] <= checker[characteristic]:
                    possible = False
            elif characteristic in ("pomeranians", "goldfish"):
                if aunt[characteristic] >= checker[characteristic]:
                    possible = False
            elif aunt[characteristic] != checker[characteristic]:
                possible = False
                break
        if possible:
            possibilities.append(idx + 1)
    return possibilities[0]
    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part2(lines))

if __name__ == "__main__":
    main()