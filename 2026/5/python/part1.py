import sys
from inputReader import inputReader
from itertools import product

"""
[A] -> Number pushed
[*A] -> Number multiplied
[/A] -> Number divided with //
[A->B] -> Digit A replaced by B
[oct] -> Change to octal representation
[bksp] -> Removes rightmost digit
"""

def push(current, number):
    return current * 10 + number

def multiply(current, number):
    return current * number

def division(current, number):
    return current // number

def arrow(current, prev, number):
    current_str = str(current)
    current_str = current_str.replace(prev, number)
    return int(current_str)

def octal(current):
    return int(format(current, "o"))

def backspace(current):
    current_str = str(current)
    if len(current_str) > 1:
        return int(current_str[:len(current_str) - 1])
    else:
        return 0
    
    
def button_possibilities(lines):
    possibilities = {}

    for button in lines[0].split():
        content = button[1:-1]  # Remove [ e ]

        if content == "oct":
            possibilities[button] = (octal, ())
        elif content == "bksp":
            possibilities[button] = (backspace, ())
        elif "->" in content:
            prev, number = content.split("->")
            possibilities[button] = (arrow, (prev, number))
        elif content.startswith("*"):
            possibilities[button] = (multiply, (int(content[1:]),))
        elif content.startswith("/"):
            possibilities[button] = (division, (int(content[1:]),))
        else:
            possibilities[button] = (push, (int(content),))

    return possibilities

def part1(lines):
    total = 0
    numbers_obtained = {}
    possibilities = button_possibilities(lines)
    combinations_3 = product(possibilities.keys(), repeat=3)
    combinations_2 = product(possibilities.keys(), repeat=2)
    combinations_1 = possibilities.keys()
    for action in combinations_1:
        current = 0
        function, args = possibilities[action]
        current = function(current, *args)
        
        if current not in numbers_obtained:
            total += current
            numbers_obtained[current] = True
            
    for action in combinations_2:
        current = 0
        for spec in action:
            function, args = possibilities[spec]
            current = function(current, *args)
            
        if current not in numbers_obtained:
            total += current
            numbers_obtained[current] = True
    
    for action in combinations_3:
        current = 0
        for spec in action:
            function, args = possibilities[spec]
            current = function(current, *args)
            
        if current not in numbers_obtained:
            total += current
            numbers_obtained[current] = True
        
    return total
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()