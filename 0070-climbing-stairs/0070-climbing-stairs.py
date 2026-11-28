class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}

        def solve(n, memo):
            if n in memo: return memo[n]

            if n == 0 or n == 1: return 1
            
            memo[n] = solve(n-1, memo) + solve(n-2, memo)
            
            return memo[n]
            

        return solve(n, memo)