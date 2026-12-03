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

def part2(lines):
    hashtags = countHashtags(lines)
    squares = 0
    for (row1, col1), (row2, col2) in combinations(hashtags.keys(), 2):
        row_distance = row2 - row1
        col_distance = col2 - col1
        
        # Calculate the other vertexes
        point3 = (row1 + row2 - col_distance, col1 + col2 + row_distance)
        point4 = (row1 + row2 + col_distance, col1 + col2 - row_distance)
        
        if any(value % 2 for value in (point3[0], point3[1], point4[0], point4[1])):
            # If they are not integers, skip them
            continue
        
        if (point3[0] // 2, point3[1] // 2) in hashtags and (point4[0] // 2, point4[1] // 2) in hashtags:
            squares += 1
    return squares // 2

    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part2(lines))

if __name__ == "__main__":
    main()