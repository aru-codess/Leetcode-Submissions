class Solution:
    def myAtoi(self, s: str) -> int:

        valid_chars = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', ' ', '-', '+']
        valid_chars2 = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

        if s and s[0] not in valid_chars: return 0

        # res = ''
        res = 0

        i = 0
        n = len(s)
        isNeg = False

        while i < n:
            if s[i] != " ": break
            i += 1

        if i == n: return 0

        if s[i] == "-" or s[i] == "+": 
            if s[i] == "-":
                isNeg = True
            i += 1


        while i < n:
            if s[i] not in valid_chars2: break
            res = res * 10 + (ord(s[i]) - ord('0'))
            # res += s[i]
            i += 1

        res = int(res) if res else 0
        if isNeg: res = -res

        if res > 2147483647: return 2147483647
        if res < -2147483648: return -2147483648


        return res


                
            

            