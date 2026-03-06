import math

def maxProfit(max_trades, daily_prices):
    n = len(daily_prices)
    # Base case
    if n == 0:
        return 0
    
    if max_trades >= n // 2:
        profit = 0
        for i in range(n - 1):
            if daily_prices[i+1] > daily_prices[i]:
                profit += daily_prices[i+1] - daily_prices[i]
        return profit
    
    # Dynamic Programming Table initialization
    dp = [[0] * n for _ in range(max_trades + 1)]
    
    # DP logic
    for i in range(1, max_trades + 1):
        max_diff = -daily_prices[0]
        for j in range(1, n):
            dp[i][j] = max(dp[i][j-1], daily_prices[j] + max_diff)
            
            max_diff = max(max_diff, dp[i-1][j] - daily_prices[j])
            
    return dp[max_trades][n-1]

# testing
max_t = 2
prices = [2000, 4000, 1000]

result = maxProfit(max_t, prices)
print(f"Maximum Profit: {result} NPR")