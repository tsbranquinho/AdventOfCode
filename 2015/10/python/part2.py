import sys
from inputReader import inputReader
    

def part1(lines):
    for line in lines:
        word = line
        for _ in range(50):
            lastNumberSeen = word[0]
            numberOfTimes = 1
            newWord = ""
            for i in range(1, len(word)):
                if word[i] == lastNumberSeen:
                    numberOfTimes += 1
                else:
                    newWord += str(numberOfTimes) + lastNumberSeen
                    numberOfTimes = 1
                    lastNumberSeen = word[i]
            newWord += str(numberOfTimes) + lastNumberSeen
            word = newWord
         
    return len(word)
    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")

    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()