class Solution(object):
    def countPyramids(self,grid):
        m=len(grid)
        n=len(grid[0])
        ans=0
        def count(grid):
            dp=[[0]*n for i in range(m)]
            count=0
            for i in range(m-1,-1,-1):
                for j in range(n):
                    if (grid[i][j]==1):
                        if (i==m-1 or j==0 or j==n-1):
                            dp[i][j]=1
                        else:
                            dp[i][j]=1+min(dp[i+1][j-1],dp[i+1][j],dp[i+1][j+1])
                        count+=dp[i][j]-1
            return count
        ans+=count(grid)
        grid.reverse()
        ans+=count(grid)
        return ans