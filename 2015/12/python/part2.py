import sys
# from inputReader import inputReader

def inputReader(path):
    file = open(path)
    lines = file.readlines()
    newfile = []
    for line in lines:
        newfile += [line.rstrip("\n")]
    file.close()
    return newfile

def findNumber(idx, line):
    negative = False
    if line[idx] == "-":
        idx += 1
        negative = True
    start = idx
    if line[idx] < "0" or line[idx] > "9":
        return None, idx + 1
    while idx < len(line) and line[idx] >= "0" and line[idx] <= "9":
        idx += 1
    if negative:
        return -(int(line[start:idx])), idx
    return int(line[start:idx]), idx

def followBracket(idx, line):
    stack = [{"type": "{", "value": 0, "red": False}]
    
    while idx < len(line):
        char = line[idx]
        
        if char in "{[":
            stack.append({"type": char, "value": 0, "red": False})
            idx += 1
        
        elif char in "}]":
            finished = stack.pop()
            if finished["red"]:
                number = 0
            else:
                number = finished["value"]
            
            idx += 1
            
            if not stack:
                return number, idx
            
            stack[-1]["value"] += number
                 
        elif char == '"':
            previous = idx - 1
            while previous >= 0 and line[previous].isspace():
                previous -= 1
                
            start = idx + 1
            idx += 1
            
            while idx < len(line):
                if line[idx] == "\\":
                    idx += 2
                elif line[idx] == '"':
                    break
                else:
                    idx += 1
            
            text = line[start:idx]
            idx += 1
            
            if (stack[-1]["type"] == "{" and previous >= 0 and line[previous] == ":" and text == "red"):
                stack[-1]["red"] = True
        
        else:
            number, idx = findNumber(idx, line)
            if number is not None:
                stack[-1]["value"] += number
    return 0, idx


def part2(lines):
    value = 0
    for line in lines:
        idx = 0
        while idx < len(line):
            if line[idx] == "{":
                number, idx = followBracket(idx+1, line)
                value += number
                continue
            number, idx = findNumber(idx, line)
            if number != None:
                value += number
    return value
    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    #lines = inputReader("2015/12/exampleInput/part2/02.txt")
    lines = inputReader(sys.argv[1])
    print(part2(lines))

if __name__ == "__main__":
    main()