import sys
from inputReader import inputReader

TOP = 0
BOTTOM = 1
LEFT = 2
RIGHT = 3

def piece_connections(piece):
    # Each will return (top, bottom, left, right)
    if piece == "|":
        return (1, 1, 0, 0)
    if piece == "-":
        return (0, 0, 1, 1)
    if piece == "#":
        return (0, 0, 0, 0)
    if piece == "F":
        return (0, 1, 0, 1)
    if piece == "7":
        return (0, 1, 1, 0)
    if piece == "L":
        return (1, 0, 0, 1)
    if piece == "J":
        return (1, 0, 1, 0)
    return None

def piece_costs(piece):
    pieces = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
        ".": 0,
        "#": 0
    }
    
    return pieces[piece]

class Point():
    def __init__(self, row, col, piece):
        self.row = row
        self.col = col
        self.piece = piece
        self.connections = piece_connections(piece)
        if piece == ".":
            self.possible = ["|", "-", "F", "7", "L", "J"]
        else:
            self.possible = [piece]
        self.calculate_cost()
            
    def calculate_cost(self):
        self.cost = piece_costs(self.piece) * (1 + self.row + self.col * 1000)
    
    def is_decided(self):
        if self.piece != ".":
            return True
        return False
    
    def neighbours(self, max_row, max_col):
        points = []
        if self.row != 0:
            points.append([self.row - 1, self.col])
        if self.row != max_row:
            points.append([self.row + 1, self.col])
        if self.col != 0:
            points.append([self.row, self.col - 1])
        if self.col != max_col:
            points.append([self.row, self.col + 1])
        return points
    
    def try_connecting(self, neighbours, max_row, max_col):
        can_connect = []
        
        for piece in self.possible:
            connections = piece_connections(piece)
            
            if self.row == 0 and connections[TOP] == 1:
                continue
            if self.row == max_row and connections[BOTTOM] == 1:
                continue
            if self.col == 0 and connections[LEFT] == 1:
                continue
            if self.col == max_col and connections[RIGHT] == 1:
                continue
            
            valid = True
            
            for point in neighbours:
                if point.row < self.row:
                    direction = TOP
                    opposite = BOTTOM
                elif point.row > self.row:
                    direction = BOTTOM
                    opposite = TOP
                elif point.col < self.col:
                    direction = LEFT
                    opposite = RIGHT
                else:
                    direction = RIGHT
                    opposite = LEFT
                    
                matches = False
            
                for neighbour_piece in point.possible:
                    neighbour_connections = piece_connections(neighbour_piece)
                
                    if connections[direction] == neighbour_connections[opposite]:
                        matches = True
                        break
            
                if not matches:
                    valid = False
                    break
            
            if valid:
                can_connect.append(piece)
        
        changed = can_connect != self.possible
        self.possible = can_connect
        
        if len(self.possible) == 1:
            self.piece = self.possible[0]
            self.connections = piece_connections(self.piece)
            self.calculate_cost()
            
        return changed
    
def parse_input(lines):
    #Position Factor 
    # Starts at 1 then add (Row) then add (Col * 1000)
    board = {}
    for row in range(len(lines)):
        board[row] = {}
        for col in range(len(lines[row])):
            board[row][col] = Point(row, col, lines[row][col])
    
    return board 
            
        
def remove_small_loops(board):
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    forced = {}

    for row in board:
        for col in board[row]:
            point = board[row][col]
            if point.piece == "#":
                continue

            position = (row, col)
            forced[position] = []

            for direction in range(4):
                connected = True

                for piece in point.possible:
                    if piece_connections(piece)[direction] == 0:
                        connected = False
                        break

                if connected:
                    row_change, col_change = directions[direction]
                    forced[position].append((row + row_change, col + col_change))

    # Group points connected by edges that are already certain.
    components = {}
    sizes = {}
    open_components = set()

    for position in forced:
        if position in components:
            continue

        component = len(sizes)
        sizes[component] = 0
        stack = [position]
        components[position] = component

        while stack:
            current = stack.pop()
            sizes[component] += 1
            if len(forced[current]) != 2:
                open_components.add(component)

            for neighbour in forced[current]:
                if neighbour not in components:
                    components[neighbour] = component
                    stack.append(neighbour)

    for component in sizes:
        if component not in open_components and sizes[component] < len(forced):
            for position in components:
                if components[position] == component:
                    row, col = position
                    board[row][col].possible = []
                    return True

    changed = False

    for row, col in forced:
        point = board[row][col]
        possible = []

        for piece in point.possible:
            if len(forced[(row, col)]) == 2:
                possible.append(piece)
                continue

            connections = piece_connections(piece)
            neighbours = []

            for direction in range(4):
                if connections[direction] == 1:
                    row_change, col_change = directions[direction]
                    neighbours.append((row + row_change, col + col_change))

            first = components[neighbours[0]]
            second = components[neighbours[1]]

            if first == second:
                circuit_size = sizes[first]
                if components[(row, col)] != first:
                    circuit_size += 1

                if circuit_size < len(forced):
                    continue

            possible.append(piece)

        if possible != point.possible:
            changed = True
            point.possible = possible

            if len(possible) == 1:
                point.piece = possible[0]
                point.connections = piece_connections(point.piece)
                point.calculate_cost()

    return changed


def deduce(board):
    max_row = len(board) - 1
    max_col = len(board[0]) - 1
    
    changed = True
    while changed:
        changed = False
        
        for row in board:
            for col in board[row]:
                point = board[row][col]
                
                if point.piece == "#":
                    continue
                    
                neighbours = []
                
                for neighbour_row, neighbour_col in point.neighbours(max_row, max_col):
                    neighbours.append(board[neighbour_row][neighbour_col])
                    
                if point.try_connecting(neighbours, max_row, max_col):
                    changed = True

                if len(point.possible) == 0:
                    return False

        # First finish matching neighbouring pieces, then check circuits.
        if not changed:
            changed = remove_small_loops(board)

            for row in board:
                for col in board[row]:
                    if len(board[row][col].possible) == 0:
                        return False

    return True


def save_board(board):
    saved = {}

    for row in board:
        for col in board[row]:
            saved[(row, col)] = board[row][col].possible.copy()

    return saved


def restore_board(board, saved):
    for row, col in saved:
        point = board[row][col]
        point.possible = saved[(row, col)].copy()

        if len(point.possible) == 1:
            point.piece = point.possible[0]
        else:
            point.piece = "."

        point.connections = piece_connections(point.piece)
        point.calculate_cost()


def dfs(board):
    if not deduce(board):
        return False

    chosen = None

    for row in board:
        for col in board[row]:
            point = board[row][col]

            if len(point.possible) > 1:
                if chosen is None or len(point.possible) < len(chosen.possible):
                    chosen = point

    if chosen is None:
        return True

    saved = save_board(board)
    possibilities = chosen.possible.copy()

    for piece in possibilities:
        restore_board(board, saved)
        chosen.possible = [piece]
        chosen.piece = piece
        chosen.connections = piece_connections(piece)
        chosen.calculate_cost()

        if dfs(board):
            return True

    restore_board(board, saved)
    return False


def part2(lines):
    board = parse_input(lines)

    if not dfs(board):
        raise ValueError("Não existe uma solução com um único circuito.")
    
    total = 0
    
    for row in board:
        for col in board[row]:
            point = board[row][col]
            total += point.cost
    return total

def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part2(lines))

if __name__ == "__main__":
    main()
