class Solution:
    def rob(self, nums: list[int]) -> int:
        dp = [-1] * (len(nums)+1)

        def solve(nums, i, dp):
            if i == 0: return nums[0]

            if i < 0: return 0

            if dp[i] != -1: return dp[i]
            
            dp[i] = max(nums[i] + solve(nums, i - 2, dp), 0 + solve(nums, i - 1, dp))

            return dp[i]

        return solve(nums, len(nums)-1, dp)