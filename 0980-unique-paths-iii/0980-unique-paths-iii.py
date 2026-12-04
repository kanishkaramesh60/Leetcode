class Solution:
    def uniquePathsIII(self, grid: List[List[int]]) -> int:
        sol=[[0]*len(grid[0]) for i in range(len(grid))]
        s1=s2=0
        w=0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1:
                    s1=i
                    s2=j
                elif int(grid[i][j])==(-1):
                    w+=1
        s=len(grid[0])*len(grid)
        t=0
        def solve(i,j,sol,c):
            nonlocal t
            if i<0 or i>=len(grid) or j<0 or j>=len(grid[0]) or grid[i][j]==-1 or sol[i][j]==1:
                return False
            if grid[i][j]==2:
                if s-w-1==c:
                    t+=1
                return False
            sol[i][j]=1
            solve(i+1,j,sol,c+1)
            solve(i,j+1,sol,c+1)
            solve(i-1,j,sol,c+1)
            solve(i,j-1,sol,c+1)
            sol[i][j]=0
            return False
        solve(s1,s2,sol,0)
        return t