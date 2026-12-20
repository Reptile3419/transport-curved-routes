def calculate_transport_cost(plan, costs):
    """Расчет суммарной стоимости перевозок."""
    total = 0

    for i in range(len(plan)):
        for j in range(len(plan[i])):
            total += plan[i][j] * costs[i][j]

    return total
