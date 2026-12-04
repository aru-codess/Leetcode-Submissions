class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        # n = len(coins)

        # dp = [[-1] * (amount + 1) for _ in range(n)]
        # def solve(idx, amount, dp):
        #     if idx == 0: return 1 if amount % coins[0] == 0 else 0

        #     if dp[idx][amount] != -1: return dp[idx][amount]

        #     take  = 0

        #     if amount >= coins[idx]:
        #         take = solve(idx, amount-coins[idx], dp)

        #     notTake = solve(idx-1, amount, dp)
            
        #     dp[idx][amount] = take + notTake
            
        #     return dp[idx][amount]

        # ans = solve(n-1, amount, dp)
        # return ans


        # --------TABULATION--------
        def solve_tabu(coins, amount):
            n = len(coins)
            dp = [[0] * (amount + 1) for _ in range(n)]

            # Base case for the first coin (row 0)
            for j in range(amount + 1):
                if j % coins[0] == 0:
                    dp[0][j] = 1

            # Start from i = 1 so row 0 isn't overwritten and i - 1 >= 0
            for i in range(1, n):
                for j in range(amount + 1):
                    notTake = dp[i - 1][j]
                    take = 0
                    if j >= coins[i]:
                        take = dp[i][j - coins[i]]

                    dp[i][j] = (take + notTake) 

            return dp[n - 1][amount]
        
        return solve_tabu(coins, amount)