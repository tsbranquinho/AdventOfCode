import sys
from inputReader import inputReader

# Is at means EXACTLY
# Is ... From means distance
# Is between means halfway

EXACT = 0
FROM = 1
BETWEEN = 2

class Points():
    def __init__(self, mode=None, x=None, y=None, dependency=None):
        self.mode = mode
        self.coordinates = [] if x is None and y is None else [x, y]
        self.dependency = [] if dependency is None else dependency
        self.dependents = []
    
    def fill_details(self, mode = None, x = None, y = None, dependency = None):
        self.mode = mode
        self.coordinates = [x, y]
        self.dependency = [] if dependency is None else dependency
    
    def add_dependents(self, name):
        self.dependents.append(name)
        
    def solved(self):
        return True if len(self.coordinates) == 2 and self.mode == EXACT else False
    
    def solve_coordinates(self, coordinatesA = None, coordinatesB = None):
        if coordinatesA == None and coordinatesB == None:
            return 
        if self.mode == FROM and len(coordinatesA) == 2:
            self.coordinates = [coordinatesA[0] + self.coordinates[0], coordinatesA[1] + self.coordinates[1]]
            self.mode = EXACT
            return
        if self.mode == BETWEEN and len(coordinatesA) == 2 and len(coordinatesB) == 2:
            self.coordinates = [(coordinatesA[0] + coordinatesB[0]) // 2, (coordinatesA[1] + coordinatesB[1]) // 2]
            self.mode = EXACT
            return
        
    def get_dependents(self):
        return self.dependents
    
    def get_coordinates(self):
        return self.coordinates
    
    def get_dependency(self):
        return self.dependency
    
    def get_mode(self):
        return self.mode
    
def parse_input(lines):
    points = {}
    for line in lines:
        line = line.split()
        name = line[0]
        mode = None
        if line[2] == "at":
            mode = EXACT
            coordinates = line[3].split(",")
            if name not in points:
                points[name] = Points(mode, int(coordinates[0]), int(coordinates[1]))
            else:
                points[name].fill_details(mode, int(coordinates[0]), int(coordinates[1]))
        elif len(line) > 4 and line[3] == "from":
            mode = FROM
            coordinates = line[2].split(",")
            dependency = line[4]
            if name not in points:
                points[name] = Points(mode, int(coordinates[0]), int(coordinates[1]), [dependency])
            else:
                points[name].fill_details(mode, int(coordinates[0]), int(coordinates[1]), [dependency])
            if dependency in points:
                points[dependency].add_dependents(name)
            else:
                points[dependency] = Points()
                points[dependency].add_dependents(name)
        elif line[2] == "between":
            mode = BETWEEN
            dependency = [line[3], line[5]]
            if name not in points:
                points[name] = Points(mode, x = None, y = None, dependency = dependency)
            else:
                points[name].fill_details(mode, x = None, y = None, dependency = dependency)
            for dep in dependency:
                if dep in points:
                    points[dep].add_dependents(name)
                else:
                    points[dep] = Points()
                    points[dep].add_dependents(name)
    return points
            

def part1(lines):
    coordinates = [0, 0]
    points = parse_input(lines)
    pending = []
    visited = set()
    for name in points:
        if points[name].solved():
            pending.append(name)
    
    while len(pending) > 0:
        current = pending.pop()
        visited.add(current)
        if current not in points:
            continue
        currentPoint = points[current]
        if currentPoint.get_mode() != EXACT:
            parent_coordinates = []
            for dep in currentPoint.get_dependency():
                if dep in points and points[dep].solved():
                    parent_coordinates.append(points[dep].get_coordinates())
                else:
                    continue
            if len(parent_coordinates) != currentPoint.get_mode():
                continue
            if len(parent_coordinates) == 1:
                currentPoint.solve_coordinates(parent_coordinates[0])
            else:
                currentPoint.solve_coordinates(parent_coordinates[0], parent_coordinates[1])
        for dependent in currentPoint.get_dependents():
            pending.append(dependent)
        if current == "SHOVEL":
            return currentPoint.get_coordinates()
        
    return coordinates

def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(",".join(map(str, part1(lines))))

if __name__ == "__main__":
    main()