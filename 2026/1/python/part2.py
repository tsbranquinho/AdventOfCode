import sys
from inputReader import inputReader
        
def part2(lines):
    ids = {}
    for id in lines:
        idNum = int(id)
        if idNum not in ids:
            ids[idNum] = 1
        else:
            ids[idNum] += 1
    number = 1
    passes = 1
    while passes <= 3:
        min = float("inf")
        minId = 0
        for id in ids:
            if ids[id] < min:
                min = ids[id]
                minId = id
        number *= minId
        ids.pop(minId)
        passes += 1
    return number
    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part2(lines))

if __name__ == "__main__":
    main()