class Solution:
    def PathWithMaxGold(self,grid: list[list[int]])->int:
        m=len(grid)
        n=len(grid[0])
        visited=[[0]*n for _ in range(m)]
        
        MaxOne=[0]
        for i in range(m):
            for j in range(n):
                if grid[i][j]!=0:
                    self.Solve(grid,i,j,m,n,visited,0,MaxOne)
                    
        return MaxOne[0]
    def Solve(self,grid,row,col,m,n,visited,MaxSum,MaxOne):
        if row<0 or row>=m or col<0 or col>=n:
            return
        if grid[row][col]==0 or visited[row][col]==1: 
            return
        visited[row][col]=1
        MaxSum+=grid[row][col]
        self.Solve(grid,row+1,col,m,n,visited,MaxSum,MaxOne)
        self.Solve(grid,row-1,col,m,n,visited,MaxSum,MaxOne)
        self.Solve(grid,row,col+1,m,n,visited,MaxSum,MaxOne)
        self.Solve(grid,row,col-1,m,n,visited,MaxSum,MaxOne)
        MaxOne[0]=max(MaxOne[0],MaxSum)
        MaxSum-=grid[row][col]
        visited[row][col]=0
s=Solution()
grid=[[1,0,7]
     ,[2,0,6]
     ,[3,4,5]
     ,[0,3,0]
     ,[9,0,20]]
grid2=[[0,6,0],[5,8,7],[0,9,0]]
print(s.PathWithMaxGold(grid2))

