def getCombinations(numIngredients):
    combinations = [[]]
    
    for i in range(numIngredients - 1):
        newCombinations = []
        
        for combination in combinations:
            remaining = 100 - sum(combination)
            
            for quantity in range(remaining + 1):
                newCombinations.append(combination + [quantity])
            print(combination)
            
        combinations = newCombinations

    for combination in combinations:
        combination.append(100 - sum(combination))
    
    return combinations

print(getCombinations(2))