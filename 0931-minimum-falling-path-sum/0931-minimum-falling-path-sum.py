class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n = len(matrix)
        m = len(matrix[0])
        
        dp = [[0] * m for _ in range(n)]
        
        # Base case: copy the first row
        for j in range(m):
            dp[0][j] = matrix[0][j]
            
        # Fill the DP table row by row
        for i in range(1, n):
            for j in range(m):
                up = matrix[i][j] + dp[i - 1][j]
                up_left = matrix[i][j] + (dp[i - 1][j - 1] if j > 0 else float('inf'))
                up_right = matrix[i][j] + (dp[i - 1][j + 1] if j < m - 1 else float('inf'))
                
                dp[i][j] = min(up, up_left, up_right)
                
        return min(dp[n - 1])
