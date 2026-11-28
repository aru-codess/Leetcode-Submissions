class Solution:
    def uniquePaths(self, m, n):
        # dp = [[-1] * n for _ in range(m)]

        # def solve(i, j, dp):
        #     # TC -> O(m * n)
        #     # SC -> O((m-1)+(n-1)) + O(m*n)

        #     if dp[i][j] != -1: return dp[i][j]
        #     if i == 0 and j == 0: return 1

        #     if i < 0 or j < 0: return 0

        #     up = solve(i-1, j, dp)
        #     left = solve(i, j-1, dp)

        #     dp[i][j] = up + left

        #     return dp[i][j]


        def solve_tabu():
            # TC -> O(m * n)
            # SC -> O(m*n)
            dpt = [[-1] * n for _ in range(m)]

            for i in range(m):
                for j in range(n):
                   
                    if i == 0 and j == 0: dpt[0][0] = 1

                    else:
                        up = left = 0

                        if i > 0: 
                            up = dpt[i-1][j]
                        if j > 0: 
                            left = dpt[i][j-1]

                        dpt[i][j] = up + left
            # print(dpt)

            return dpt[m-1][n-1]

        
        def solve_tabu_space_opti():
            # TC -> O(m * n)
            # SC -> O(2n)
            cur = [-1] * n
            prev = [-1] * n

            for i in range(m):
                for j in range(n):
                   
                    if i == 0 and j == 0: cur[0] = 1

                    else:
                        up = left = 0

                        if i > 0: 
                            up = prev[j]
                        if j > 0: 
                            left = cur[j-1]

                        cur[j] = up + left
                    prev = cur
            # print(dpt)

            return prev[n-1]

        return solve_tabu_space_opti()