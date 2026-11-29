import sys
from inputReader import inputReader

def parseInput(lines):
    ingredients = []
    for line in lines:
        line = line.split(" ")
        newIngredient = []
        for el in line:
            el = el.split(",")
            for el2 in el:
                try:
                    newIngredient.append(int(el2))
                except ValueError:
                    pass
        ingredients.append(newIngredient)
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

def checkCalories(ingredients, quantities):
    calories = 0
    for i in range(len(quantities)):
        calories += ingredients[i][4] * quantities[i]
    return calories == 500
        
        
def part2(lines):
    maxIngredients = 100
    ingredients = parseInput(lines)
    numIngredients = len(ingredients)
    combinations = getCombinations(numIngredients, maxIngredients)
    maxProduct = 0
    for combination in combinations:
        if not checkCalories(ingredients, combination):
            continue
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
    print(part2(lines))

if __name__ == "__main__":
    main()