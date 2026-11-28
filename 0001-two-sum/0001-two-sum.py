class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        mpp = {}

        for idx, item in enumerate(nums):
            required = target - item

            if required in mpp:
                return [idx, mpp[required]]

            mpp[item] = idx
        
