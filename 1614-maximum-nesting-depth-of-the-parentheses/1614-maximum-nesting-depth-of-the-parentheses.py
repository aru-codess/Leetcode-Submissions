class Solution:
    def maxDepth(self, s: str) -> int:
        stack = []
        maxi = 0

        for it in s:
            if it == "(":
                stack.append(it)
                maxi = max(maxi, len(stack))
            elif it == ")":
                stack.pop()

        return maxi