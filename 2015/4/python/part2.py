import sys
from inputReader import inputReader
import hashlib

def part2(lines):
    num = 1
    secret_key = lines[0]
    found = False
    while not found:
        input_to_test = secret_key + str(num)
        hash = hashlib.md5(input_to_test.encode()).hexdigest()
        if hash.startswith('000000'):
            found = True
            return num
        num += 1
    return num
    
    
def main():
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")

    lines = inputReader(sys.argv[1])
    print(part2(lines))

if __name__ == "__main__":
    main()