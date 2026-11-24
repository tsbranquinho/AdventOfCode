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

def part2(lines):
    # Example is after 1000 seconds
    # Part 1 is after 2503 seconds
    reindeers = parseInput(lines)
    state = {}
    for reindeer in reindeers:
        #state[reindeer] = [STATE, DURATION, DISTANCE, POINTS]
        state[reindeer] = ["ACTIVE", 0, 0, 0]
    for second in range(1, PART1_TIME+1):
        maxDistance = [None, 0]
        for reindeer in reindeers:
            mode = state[reindeer][0]
            duration = state[reindeer][1]
            if mode == "ACTIVE":
                if duration == reindeers[reindeer][1] - 1:
                    state[reindeer][0] = "REST"
                    state[reindeer][1] = -1
                state[reindeer][1] += 1
                state[reindeer][2] += reindeers[reindeer][0]
            else:
                if duration == reindeers[reindeer][2] - 1:
                    state[reindeer][0] = "ACTIVE"
                    state[reindeer][1] = -1
                state[reindeer][1] += 1
            distance = state[reindeer][2]
            if distance > maxDistance[1]:
                maxDistance = [reindeer, distance]
        for reindeer in state:
            if state[reindeer][2] == maxDistance[1]:
                state[reindeer][3] += 1
    maxPoints = 0
    for reindeer in state:
        if state[reindeer][3] > maxPoints:
            maxPoints = state[reindeer][3]
    return maxPoints
                
            
    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part2(lines))

if __name__ == "__main__":
    main()