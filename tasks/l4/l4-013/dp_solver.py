def knapsack(weights, values, capacity):
    """0/1ナップサック問題 - 現在の実装は指数時間"""
    n = len(weights)

    def solve(i, remaining):
        if i == n or remaining == 0:
            return 0
        if weights[i] > remaining:
            return solve(i + 1, remaining)
        include = values[i] + solve(i + 1, remaining - weights[i])
        exclude = solve(i + 1, remaining)
        return max(include, exclude)

    return solve(0, capacity)
