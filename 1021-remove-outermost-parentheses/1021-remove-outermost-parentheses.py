class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        stack = []
        n = len(s)
        i = 0

        start = end = 0
        res = ""

        while i < n:
            if s[i] == "(":
                stack.append(s[i])

            elif s[i] == ")":
                stack.pop()

                if not stack:
                    res += s[start+1:i]
                    start = i + 1
            i += 1

        return res