import sys
from inputReader import inputReader
from itertools import product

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
        if self.is_decided():
            return False
        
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
            
        
def part1(lines):
    board = parse_input(lines)
    max_row = len(board) - 1
    max_col = len(board[0]) - 1
    
    changed = True
    while changed:
        changed = False
        
        for row in board:
            for col in board[row]:
                point = board[row][col]
                
                if point.is_decided():
                    continue
                    
                neighbours = []
                
                for neighbour_row, neighbour_col in point.neighbours(max_row, max_col):
                    neighbours.append(board[neighbour_row][neighbour_col])
                    
                if point.try_connecting(neighbours, max_row, max_col):
                    changed = True
    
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
    print(part1(lines))

if __name__ == "__main__":
    main()