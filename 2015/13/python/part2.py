import sys
from inputReader import inputReader
from itertools import permutations

def parseInput(lines):
    relations = {}
    for line in lines:
        line = line.split(" ")
        first = line[0]
        action = line[2]
        num = int(line[3])
        second = line[10][:len(line[10])-1]
        if first not in relations:
            relations[first] = {}
        relations[first][second] = num if action == "gain" else -num
    return relations

def part2(lines):
    relations = parseInput(lines)
    seatingArrangement = []
    for name in relations:
        seatingArrangement.append(name)
    seatingArrangement.append(None)
    maxHappiness = float('-inf')
    for arrangement in permutations(seatingArrangement):
        happiness = 0
        for i in range(len(arrangement)):
            left = i - 1
            right = i + 1
            person = arrangement[i]
            if i == len(arrangement) - 1:
                right = 0
            person_left = arrangement[left]
            person_right = arrangement[right]
            if person == None:
                continue
            if person_left != None:
                happiness += relations[person][person_left]
            if person_right != None:
                happiness += relations[person][person_right]
        if happiness > maxHappiness:
            maxHappiness = happiness
    return maxHappiness
    
    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part2(lines))

if __name__ == "__main__":
    main()