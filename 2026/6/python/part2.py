import sys
from inputReader import inputReader
from itertools import product

id1 = (47, 30)
id2 = (29, 59)
id3 = (56, 35)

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

def distances_from(lights, id):
    pending = [id]
    visited = {id}
    distances = {id: 0}

    while len(pending) > 0:
        current = pending.pop(0)
        for neighbor in lights[current]:
            if neighbor not in visited:
                pending.append(neighbor)
                visited.add(neighbor)
                distances[neighbor] = distances[current] + 1

    return distances

def part2(lines):
    lights, max_connections = parse_input(lines)
    corners = []
    for new_id in lights:
        if len(lights[new_id]) == 2:
            corners.append(new_id)

    corner1 = corners[0]
    distances1 = distances_from(lights, corner1)

    # The opposite corner is further away than the adjacent ones
    corner2 = corners[1]
    for new_id in corners[2:]:
        if distances1[new_id] < distances1[corner2]:
            corner2 = new_id

    distances2 = distances_from(lights, corner2)
    side = distances1[corner2]
    coordinates = {}
    for new_id in lights:
        x = (distances1[new_id] - distances2[new_id] + side) // 2
        y = distances1[new_id] - x
        coordinates[new_id] = (x, y)

    # Swap the axis and the signs allows to test all 8 orientations
    for swap in (False, True):
        for sign_x, sign_y in product((1, -1), repeat=2):
            transformed = {}
            for new_id in coordinates:
                x, y = coordinates[new_id]
                if swap:
                    x, y = y, x
                transformed[new_id] = (x * sign_x, y * sign_y)

            dx = id1[0] - transformed[1][0]
            dy = id1[1] - transformed[1][1]
            position2 = (transformed[2][0] + dx, transformed[2][1] + dy)
            position3 = (transformed[3][0] + dx, transformed[3][1] + dy)

            if position2 == id2 and position3 == id3:
                x, y = transformed[2026]
                return f"{x + dx},{y + dy}"

    return 0, 0

def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part2(lines))

if __name__ == "__main__":
    main()
