import sys
from inputReader import inputReader

def parseInput(lines):
    ingredients = []
    for line in lines:
        line = line.split(" ")
        name = line[0][:len(line[0])-1]
        newIngredient = []
        for el in line:
            if len(newIngredient) == 4:
                ingredients.append(newIngredient)
                break
            try:
                newIngredient.append(int(el[:len(el)-1]))
            except ValueError:
                pass
    return ingredients

def calculateIngredientFactor(position, quantities, ingredients):
    factor = 0
    for i in range(len(quantities)):
        factor += quantities[i] * ingredients[i][position]
    return factor if factor > 0 else 0

def getCombinations(numIngredients, maxIngredients):
    combinations = [[]]
    
    for i in range(numIngredients - 1):
        newCombinations = []
        
        for combination in combinations:
            remaining = maxIngredients - sum(combination)
            
            for quantity in range(remaining + 1):
                newCombinations.append(combination + [quantity])
            
        combinations = newCombinations

    for combination in combinations:
        combination.append(maxIngredients - sum(combination))
    
    return combinations
        
        
def part1(lines):
    maxIngredients = 100
    ingredients = parseInput(lines)
    numIngredients = len(ingredients)
    combinations = getCombinations(numIngredients, maxIngredients)
    maxProduct = 0
    for combination in combinations:
        product = 1
        for i in range(4):
            product *= calculateIngredientFactor(i, combination, ingredients)
        if product > maxProduct:
            maxProduct = product
    return maxProduct
    
def main():
    
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")
    
    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()