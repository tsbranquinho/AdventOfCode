import sys
from inputReader import inputReader

forbiddenStrings = {
    "ab": True,
    "cd": True,
    "pq": True,
    "xy": True
}

vowels = {
    "a": True,
    "e": True,
    "i": True,
    "o": True,
    "u": True
}

def part1(lines):
    niceCount = 0
    for word in lines:
        vowelCount = 0
        forbidden = False
        followingDouble = False
        for idx in range(len(word)):
            if idx != len(word) - 1:
                if word[idx:idx+2] in forbiddenStrings:
                    forbidden = True
                    break
                if word[idx] == word[idx + 1]:
                    followingDouble = True
            if word[idx] in vowels:
                vowelCount += 1
        if vowelCount >= 3 and not forbidden and followingDouble:
            niceCount += 1
    return niceCount
    
    
def main():
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")

    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()