class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        counter = {0: 0, 1: 0, 2: 0}

        for it in nums:
            counter[it] += 1

        i = 0
        for it in counter:
            while counter[it]:
                nums[i] = it
                i += 1
                counter[it] -= 1
                
