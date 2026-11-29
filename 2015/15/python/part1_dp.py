import sys
from inputReader import inputReader

TOTAL_SPOONS = 100

def parseInput(lines):
    ingredients = {}
    for line in lines:
        name, properties = line.split(": ")
        properties = properties.split(", ")
        values = []
        # As primeiras quatro propriedades entram na pontuacao; calorias nao.
        for property in properties[:4]:
            value = int(property.split(" ")[1])
            values.append(value)
        ingredients[name] = values
    return ingredients

def part1(lines):
    ingredients = parseInput(lines)
    ingredientValues = list(ingredients.values())

    # dp[t] guarda os totais (capacity, durability, flavor, texture)
    # possiveis com exatamente t colheres dos ingredientes ja processados.
    # Precisamos dos quatro totais: guardar so a melhor pontuacao parcial
    # podia eliminar uma receita que seria melhor com os proximos ingredientes.
    dp = []
    for spoons in range(TOTAL_SPOONS + 1):
        dp.append(set())

    # Sem ingredientes, so e possivel usar zero colheres.
    dp[0].add((0, 0, 0, 0))

    for i in range(len(ingredientValues)):
        capacity, durability, flavor, texture = ingredientValues[i]

        # Esta e a camada seguinte da DP. A camada anterior fica disponivel
        # enquanto experimentamos as quantidades deste ingrediente.
        newDp = []
        for spoons in range(TOTAL_SPOONS + 1):
            newDp.append(set())

        for usedSpoons in range(TOTAL_SPOONS + 1):
            remainingSpoons = TOTAL_SPOONS - usedSpoons
            minQuantity = 0
            if i == len(ingredientValues) - 1:
                # O ultimo ingrediente tem de preencher as colheres restantes.
                minQuantity = remainingSpoons

            for totals in dp[usedSpoons]:
                for quantity in range(minQuantity, remainingSpoons + 1):
                    newTotals = (
                        totals[0] + quantity * capacity,
                        totals[1] + quantity * durability,
                        totals[2] + quantity * flavor,
                        totals[3] + quantity * texture
                    )
                    # Um set junta estados iguais: se duas receitas chegam
                    # aos mesmos totais com as mesmas colheres, basta guardar uma.
                    newDp[usedSpoons + quantity].add(newTotals)

        # Agora dp passa a incluir tambem o ingrediente que acabamos de usar.
        dp = newDp

    maxScore = 0
    for totals in dp[TOTAL_SPOONS]:
        score = 1
        for total in totals:
            # So agora limitamos os negativos a zero. Durante a DP,
            # outro ingrediente ainda podia compensar uma propriedade negativa.
            score *= max(0, total)
        if score > maxScore:
            maxScore = score
    return maxScore

def main():
    if len(sys.argv) != 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} <caminho_do_input>")

    lines = inputReader(sys.argv[1])
    print(part1(lines))

if __name__ == "__main__":
    main()
