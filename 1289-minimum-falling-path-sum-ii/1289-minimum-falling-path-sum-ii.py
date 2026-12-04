class Solution:
    def minFallingPathSum(self, grid: list[list[int]]) -> int:
        dp=[[0]*len(grid) for i in range(len(grid))]
        for i in range(len(grid)):
            for j in range(len(grid)):
                if i==0:
                    dp[i][j]=grid[i][j]
                else:
                    b=float('inf')
                    for k in range(0,len(grid)):
                        if k!=j:
                            b=min(dp[i-1][k],b)
                    dp[i][j]=grid[i][j]+b
        print(dp)
        return min(dp[len(grid)-1])