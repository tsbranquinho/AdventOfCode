import sys
from inputReader import inputReader

def inputReader(path):
    file = open(path)
    lines = file.readlines()
    newfile = []
    for line in lines:
        newfile += [line.rstrip("\n")]
    file.close()
    return newfile

operations = {
    "AND": "&",
    "OR": "|",
    "LSHIFT": "<<",
    "RSHIFT": ">>",
    "NOT": "~",
    "EQUAL": "="
}

def getFactors(line):
    return line.split(" -> ")

def variableToStore(factors):
    return factors[1]

def getOperands(factors):
    calculation = factors[0].split(" ")
    if len(calculation) == 1:
        return "EQUAL", [calculation[0]]
    elif len(calculation) == 2:
        return "NOT", [calculation[1]]
    else:
        return calculation[1], [calculation[0], calculation[2]]
        
class Variable:
    def __init__(self, name, operation=None, operands=[]):
        self.name = name
        self.operation = operation
        self.operands = operands
        self.readiness = False
        self.parent = []
        self.values = [None, None] if operation not in ("EQUAL", "NOT") else [None]
        self.trueValue = None
        self.addParents()
        if len(self.parent) == 0:
            self.trueValue = self.calculate(self.operation, self.values)
            self.readiness = True
        self.dependents = []
            
    def addParents(self):
        for i in range(len(self.operands)):
            if self.operands[i][0] >= '0' and self.operands[i][0] <= '9':
                self.values[i] = int(self.operands[i])
            elif self.operands[i] not in self.parent:
                self.parent.append(self.operands[i])
                readiness = False
    
    def hasParents(self):
        return True if len(self.parent) != 0 else False
    
    def addDependents(self, variable):
        self.dependents.append(variable)
    
    def removeParent(self, variable):
        self.parent.remove(variable)
    
    def solvedValues(self, value, variable):
        for i in range(len(self.operands)):
            if self.operands[i] == variable:
                self.values[i] = value
                
    def calculate(self, operation, values):
        if self.readiness == False:
            return None
        if operation == "EQUAL":
            return values[0]
        elif operation == "NOT":
            return ~values[0]
        else:
            return eval(f"{values[0]}{operations[operation]}{values[1]}")
        
    def addOperation(self, operation):
        self.operation = operation
        if operation in ("EQUAL", "NOT"):
            self.values = [None]
        
    def addOperands(self, operands):
        self.operands = operands
        self.addParents()

def part1(lines):
    wires = {}
    ready = []
    for line in lines:
        factors = getFactors(line)
        variable = variableToStore(factors)
        operation, operands = getOperands(factors)
        if variable not in wires:
            wires[variable] = Variable(variable, operation, operands)
        else:
            wires[variable].addOperation(operation)
            wires[variable].addOperands(operands)
        for operand in operands:
            if operand[0] >= '0' and operand[0] <= '9':
                pass
            else:
                if operand not in wires:
                    wires[operand] = Variable(operand)
                wires[operand].addDependents(variable)        
        if wires[variable].hasParents() == False:
            ready.append(wires[variable])
    while len(ready) != 0:
        variable: Variable = ready.pop(0)
        variable.trueValue = variable.calculate(variable.operation, variable.values)
        if variable.name == "a":
            return variable.trueValue
        for dependent in variable.dependents:
            auxVariable: Variable = wires[dependent]
            auxVariable.removeParent(variable.name)
            auxVariable.solvedValues(variable.trueValue, variable.name)
            if auxVariable.hasParents() == False:
                if auxVariable.name == "a":
                    ready = []
                ready.append(auxVariable)
                auxVariable.readiness = True
        
    return wires["a"].trueValue
def main():
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")

    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()