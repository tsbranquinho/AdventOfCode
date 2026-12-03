import sys
from inputReader import inputReader
from itertools import combinations

def countHashtags(lines):
    hashtags = {}
    for row in range(len(lines)):
        for col in range(len(lines[row])):
            if lines[row][col] == "#":
                hashtags[(row, col)] = True
    return hashtags

#def isSquare(point1, point2, point3, point4):
#    points = [point1, point2, point3, point4]
#    distances = []
#    
#    for i in range(4):
#        for j in range(i + 1, 4):
#            row_diff = points[i][0] - points[j][0]
#            col_diff = points[i][1] - points[j][1]
#            distances.append(row_diff**2 + col_diff**2)
#    
#    distances.sort()
#    return (distances[0] > 0 and 
#            distances[0] == distances[1] == distances[2] == distances[3] and
#            distances[4] == distances[5] == 2 * distances[0])

def part1(lines):
    hashtags = countHashtags(lines)
    squares = 0
    for row, col in hashtags:
        for size in range(1, len(lines) - row):
            if ((row, col + size) in hashtags and (row + size, col) in hashtags and (row + size, col + size) in hashtags):
                squares += 1
    return squares

    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()