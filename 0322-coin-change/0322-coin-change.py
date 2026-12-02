class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        n = len(coins)

        dp = [[-1] * (amount + 1) for _ in range(n)]

        def solve(idx, amount, dp):
            if idx == 0: return amount // coins[0] if amount % coins[0] == 0 else 1e9

            if dp[idx][amount] != -1: return dp[idx][amount]

            take  = 1e9

            if amount >= coins[idx]:
                take = 1 + solve(idx, amount-coins[idx], dp)

            notTake = solve(idx-1, amount, dp)
            
            dp[idx][amount] = min(take, notTake)
            
            return dp[idx][amount]

        ans = solve(n-1, amount, dp)

        return -1 if ans == 1e9 else ans