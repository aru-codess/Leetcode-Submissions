class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        mpp = {0: 1}

        pre_sum = 0
        cnt = 0

        for it in nums:
            pre_sum += it
            remaining = pre_sum - k
            cnt += mpp.get(remaining, 0)
            mpp[pre_sum] = mpp.get(pre_sum, 0) + 1

            # if remaining in mpp: cnt += mpp[remaining]

            # if pre_sum in mpp: mpp[pre_sum] += 1
            # else: mpp[pre_sum] = 1


            # print(mpp)
        return cnt