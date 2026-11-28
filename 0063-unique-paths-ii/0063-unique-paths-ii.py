class Solution:
    def uniquePathsWithObstacles(self, matrix):
        dp = [[-1] * len(matrix[0]) for _ in range(len(matrix))]

        def solve(matrix, i, j, dp):
            if i >= 0 and j >= 0 and matrix[i][j] == 1: return 0

            if i == 0 and j == 0: return 1

            if i < 0 or j < 0: return 0

            if dp[i][j] != -1: return dp[i][j]

            up = solve(matrix, i-1, j, dp)
            left = solve(matrix, i, j-1, dp)

            dp[i][j] = up + left

            return dp[i][j]

        return solve(matrix, len(matrix) - 1, len(matrix[0]) - 1, dp)