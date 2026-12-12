class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # recurrence: dp[i] is how many coins to get to amount i
        # check every coin for each amount
        # if the coin - amount >= 0
        # we use the coin and however many couns for amount - coin
        # dp[i] is updated to min(option, dp[i])
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0
        for i in range(1,len(dp)):
            for coin in coins:
                if i - coin >= 0:
                    dp[i] = min(dp[i], 1 + dp[i - coin])
        return dp[amount] if dp[amount] != (amount + 1) else -1

