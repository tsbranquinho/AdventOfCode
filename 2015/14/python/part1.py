import sys
from inputReader import inputReader

EXAMPLE_TIME = 1000
PART1_TIME = 2503

def parseInput(lines):
    
    reindeers = {}
    for line in lines:
        line = line.split(" ")
        name = line[0]
        velocity = int(line[3])
        duration = int(line[6])
        rest = int(line[13])
        reindeers[name] = [velocity, duration, rest]
    return reindeers

def part1(lines):
    # Example is after 1000 seconds
    # Part 1 is after 2503 seconds
    reindeers = parseInput(lines)
    maximumDistance = 0
    for reindeer in reindeers:
        velocity = reindeers[reindeer][0]
        duration = reindeers[reindeer][1]
        rest = reindeers[reindeer][2]
        fit = PART1_TIME // (duration + rest)
        remainder = PART1_TIME % (duration + rest)
        distance = velocity * duration * fit
        if duration < remainder:
            distance += velocity * duration
        else:
            distance += velocity * remainder
        if distance > maximumDistance:
            maximumDistance = distance
    return maximumDistance
    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()