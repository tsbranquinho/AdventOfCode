import sys
from inputReader import inputReader

def dijsktraSolve(cities, cityStart, cityEnd):
    visited = frozenset([cityStart])
    pending = [(0, cityStart, visited)]
    
    distances = {(cityStart, visited): 0}
    longest = 0
    
    while pending:
        current = max(pending, key=lambda entry: entry[0])
        pending.remove(current)
        
        currentCost, currentCity, visited = current
        state = (currentCity, visited)
        
        if currentCost < distances[state]:
            continue
        
        if currentCity == cityEnd:
            if len(visited) == len(cities):
                longest = max(longest, currentCost)
            continue
            
        for neighbor, cost in cities[currentCity].items():
            if neighbor in visited:
                continue
            
            newVisited = visited | {neighbor}
            newCost = currentCost + cost
            newState = (neighbor, newVisited)
            if newCost > distances.get(newState, 0):
                distances[newState] = newCost
                pending.append((newCost, neighbor, newVisited))
                
    return longest
        
    

def part2(lines):
    value = 0
    cities = {}
    for line in lines:
        line = line.split(" to ")
        cityA = line[0]
        cityB = (line[1].split(" = "))[0]
        cost = (line[1].split(" = "))[1]
        if cityA not in cities:
            cities[cityA] = {}
        if cityB not in cities:
            cities[cityB] = {}
        cities[cityA][cityB] = int(cost)
        cities[cityB][cityA] = int(cost)
    pathsSeen = {}
    for cityStart in cities:
        for cityEnd in cities[cityStart]:
            pathChecking = cityEnd + cityStart
            if pathChecking in pathsSeen:
                continue
            pathsSeen[pathChecking] = True
            cost = dijsktraSolve(cities, cityStart, cityEnd)
            if cost > value:
                value = cost       
    return value
    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")

    lines = inputReader(sys.argv[1])
    print(part2(lines))

if __name__ == "__main__":
    main()