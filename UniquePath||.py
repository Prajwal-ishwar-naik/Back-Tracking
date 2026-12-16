class Solution:
   
    def UniquePath3(self,grid:list[list[int]])->int:
        self.count=0
        m=len(grid)
        n=len(grid[0])
        totalpath=0
        row,col=0,0
        visited=[[0]*n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1:
                    row,col=i,j
                    totalpath+=1
                elif grid[i][j]==-1:

                    continue
                else:
                    totalpath+=1
                
       
        self.Solve(grid,row,col,1,m,n,totalpath,visited)
        return self.count
    def Solve(self,grid,row,col,PathCount,m,n,totalpath,visited):
        if row<0 or row>=m or col<0 or col>=n:
            return
        if grid[row][col]==-1 or visited[row][col]==1:
            return
        if grid[row][col]==2 and PathCount==totalpath:
            self.count+=1
            return
        
        if grid[row][col]==2:
            return
        visited[row][col]=1

        PathCount+=1
        self.Solve(grid,row+1,col,PathCount,m,n,totalpath,visited)
        PathCount-=1

        PathCount+=1
        self.Solve(grid,row-1,col,PathCount,m,n,totalpath,visited)
        PathCount-=1

        PathCount+=1
        self.Solve(grid,row,col+1,PathCount,m,n,totalpath,visited)   
        PathCount-=1 

        PathCount+=1
        self.Solve(grid,row,col-1,PathCount,m,n,totalpath,visited)
        PathCount-=1

        visited[row][col]=0
            
        

s=Solution()
grid=[[1,0,0,0],[0,0,0,0],[0,0,2,-1]]
grid2=[[0,1],[2,0]]
print(s.UniquePath3(grid))



# class Solution:
#     def UniquePath3(self,grid:list[list[int]])->int:
#         self.count=0
#         m=len(grid)
#         n=len(grid[0])
#         totalpath=0
#         row,col=0,0
#         visited=[[0]*n for _ in range(m)]
#         for i in range(m):
#             for j in range(n):
#                 if grid[i][j]==1:
#                     row,col=i,j
#                     totalpath+=1
#                 elif grid[i][j]==-1:

#                     continue
#                 else:
#                     totalpath+=1
                
       
#         self.Solve(grid,row,col,1,m,n,totalpath,visited)
#         return self.count
#     def Solve(self,grid,row,col,PathCount,m,n,totalpath,visited):
#         if row<0 or row>=m or col<0 or col>=n:
#             return
#         if grid[row][col]==-1 or visited[row][col]==1:
#             return
#         if grid[row][col]==2 and PathCount==totalpath:
#             self.count+=1
#             return
        
#         if grid[row][col]==2:
#             return
#         visited[row][col]=1
#         self.Solve(grid,row+1,col,PathCount+1,m,n,totalpath,visited)
#         self.Solve(grid,row-1,col,PathCount+1,m,n,totalpath,visited)
#         self.Solve(grid,row,col+1,PathCount+1,m,n,totalpath,visited)           
#         self.Solve(grid,row,col-1,PathCount+1,m,n,totalpath,visited)
#         visited[row][col]=0
            
        

# s=Solution()
# grid=[[1,0,0,0],[0,0,0,0],[0,0,2,-1]]
# grid2=[[0,1],[2,0]]
# print(s.UniquePath3(grid))

