class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # APPROACH 1
        # Using Temp Array, TC -> O(2N), SC -> O(N)

        # APPROACH 2, TC -> O(N), SC -> O(1)
        i = j = 0
        n = len(nums)

        while j < n:
            if nums[j] != 0:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
            j += 1