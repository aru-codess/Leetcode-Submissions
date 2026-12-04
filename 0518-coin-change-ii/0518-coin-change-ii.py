class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        n = len(coins)

        dp = [[-1] * (amount + 1) for _ in range(n)]
        def solve(idx, amount, dp):
            if idx == 0: return 1 if amount % coins[0] == 0 else 0

            if dp[idx][amount] != -1: return dp[idx][amount]

            take  = 0

            if amount >= coins[idx]:
                take = solve(idx, amount-coins[idx], dp)

            notTake = solve(idx-1, amount, dp)
            
            dp[idx][amount] = take + notTake
            
            return dp[idx][amount]

        ans = solve(n-1, amount, dp)
        return ans