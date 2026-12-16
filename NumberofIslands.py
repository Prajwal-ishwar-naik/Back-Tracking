class Solution:
  def NumberofIslands(self,grid):
    m=len(grid)
    n=len(grid[0])
    steps=0
    visited=[[0] * n for _ in range(m)]
    for i in range(m):
      for j in range(n):
        if grid[i][j]=="1" and visited[i][j]==0:
          steps+=1
          self.Solve(grid,m,n,i,j,visited)
    return steps
  def Solve(self,grid,m,n,i,j,visited):
    if i<0 or i>=m or j<0 or j>=n:
      return
    if grid[i][j]=="0" or visited[i][j]==1:
      return
    
    visited[i][j]=1
    self.Solve(grid,m,n,i+1,j,visited)
    self.Solve(grid,m,n,i-1,j,visited)
    self.Solve(grid,m,n,i,j+1,visited)
    self.Solve(grid,m,n,i,j-1,visited)
      
    
  
s=Solution() 
print(s.NumberofIslands([
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]))
