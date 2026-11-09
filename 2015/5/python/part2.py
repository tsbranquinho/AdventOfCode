import sys
from inputReader import inputReader

def part2(lines):
    niceCount = 0
    for word in lines:
        second_last_letter = [None, None]
        pairLetters = {}
        foundPair = False
        foundEqualLetters = False
        for idx in range(len(word)):
            if idx != len(word) - 1:
                if word[idx:idx+2] not in pairLetters:
                    pairLetters[word[idx:idx+2]] = (idx, idx+1)
                elif idx != pairLetters[word[idx:idx+2]][1]:
                    foundPair = True
            letter = second_last_letter.pop(0)
            second_last_letter.append(word[idx])
            if letter == word[idx]:
                foundEqualLetters = True
            if foundEqualLetters and foundPair:
                niceCount += 1
                break
    return niceCount

def main():
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")

    lines = inputReader(sys.argv[1])
    print(part2(lines))

if __name__ == "__main__":
    main()