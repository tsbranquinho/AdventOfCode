import sys
from inputReader import inputReader
from enum import Enum

def requirementOne(password):
    # Sequence of increasing 3 letters
    sequence = 1
    for i in range(1, len(password)):
        if ord(password[i]) == ord(password[i - 1]) + 1:
            sequence += 1
        else:
            sequence = 1
        if sequence == 3:
            return True
    return False

def requirementTwo(password, length):
    for i in range(len(password)):
        if password[i] in ("i", "o", "l"):
            return i
    return length # not a valid index

def requirementThree(password):
    # Two different pairs of double letters
    pair = ""
    for i in range(1, len(password)):
        if password[i] == password[i - 1]:
            if pair == "":
                pair = password[i]
            elif password[i] != pair:
                return True
    return False

def nextLetter(letter):
    if letter == "z":
        return "a"
    return chr(ord(letter) + 1)

def nextWord(word):
    idx = len(word) - 1
    while idx >= 0:
        letter = nextLetter(word[idx])
        word = word[:idx] + letter + word[idx + 1:]
        if letter != "a":
            return word

        idx -= 1
    return word

def part2(lines):
    for line in lines:
        password = nextWord(line)
        length = len(password)
        found = 0
        while found != 2:
            r1 = requirementOne(password)
            r2 = requirementTwo(password, length)
            r3 = requirementThree(password)
            if r2 != length:
                # Means it failed, so we need to skip all password with that letter
                # Example
                # abciabc
                # length is 7
                # i is in position 3
                # so we need to grab abc and then replace i with the next letter
                # so it is j and then follow j with a 7-(3+1) a's
                password = password[:r2] + nextLetter(password[r2]) + "a"*(length - (r2 + 1))
                continue
            if not r3:
                # Means we don't have two different pairs of double letters
                # We could skip until the next word that has that
                # TODO
                while not requirementThree(password):
                    password = nextWord(password)
                continue
            if not r1:
                password = nextWord(password)
                continue
            found += 1
            if found == 1:
                password = nextWord(password)
    return password
    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part2(lines))

if __name__ == "__main__":
    main()