import sys
from inputReader import inputReader
from itertools import product

def parse_input(lines):
    lights = {}
    for line in lines:
        line = line.split("-")
        id = int(line[0])
        line = line[1].split(",")
        if id not in lights:
            lights[id] = []
        for el in line:
            neighbor = int(el)
            lights[id].append(int(neighbor))
            if neighbor not in lights:
                lights[neighbor] = [id]
            else:
                lights[neighbor].append(id)
    
    max_connections = 0
    for id in lights:
        if len(lights[id]) > max_connections:
            max_connections = len(lights[id])
            
    return lights, max_connections

def part1(lines):
    id = 0
    lights, max_connections = parse_input(lines)
    border = []
    for new_id in lights:
        if len(lights[new_id]) < max_connections:
            border.append(new_id)
    
    pending = [(new_id, 0) for new_id in border]
    visited = set()
    for new_id in border:
        visited.add(new_id)
    
    max_distance = 0
    while len(pending) > 0:
        current = pending.pop(0)
        for neighbor in lights[current[0]]:
            if neighbor not in visited:
                pending.append((neighbor, current[1] + 1))
                visited.add(neighbor)
                if current[1] + 1 > max_distance:
                    max_distance = current[1] + 1
                    id = neighbor
    return id

def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()