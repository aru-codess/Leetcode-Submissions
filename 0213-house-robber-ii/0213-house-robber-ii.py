class Solution:
    def rob(self, money):
        n = len(money)

        if n == 1: return money[0]

        def solve(money, i, dp):
            if i == 0: return money[0]

            if i < 0: return 0

            if dp[i] != -1: return dp[i]
            
            dp[i] = max(money[i] + solve(money, i - 2, dp), 0 + solve(money, i - 1, dp))

            print(dp[i])


            return dp[i]

        dp = [-1] * (len(money)+1)

        ans1 = solve(money[1:], n-2, dp)
        
        dp = [-1] * (len(money)+1)

        ans2 = solve(money[:n-1], n-2, dp)

        print(ans1, ans2, money[1:], money[:n-1])

        return max(ans1, ans2)

            