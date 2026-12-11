class Solution:
    def beautySum(self, s: str) -> int:
        n = len(s)
        sumOfBeauty = 0

        for i in range(n):
            for j in range(i, n):
                freq = [0] * 26
                for k in range(i, j + 1):
                    freq[ord(s[k]) - 97] += 1

                maxi = float('-inf')
                mini = float('inf')
                for diff in freq:
                    if diff > 0:
                        maxi = max(maxi, diff)
                        mini = min(mini, diff)

                sumOfBeauty += (maxi - mini)

        return sumOfBeauty