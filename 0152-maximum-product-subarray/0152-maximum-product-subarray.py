class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        pre = suf = 1
        n = len(nums)
        maxi = -99999999

        for idx in range(n):
            if pre == 0: pre = 1
            if suf == 0: suf = 1

            pre *= nums[idx]
            suf *= nums[n-idx-1]

            maxi = max(maxi, pre, suf)

        return maxi