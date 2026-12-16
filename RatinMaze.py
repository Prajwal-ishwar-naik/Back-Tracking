class Solution:
    def RatinMaze(self,maze:list[list[int]])->list[str]:
        m=len(maze)
        n=len(maze[0])
        if maze[m-1][n-1]==0 or maze[0][0]==0:
            return []
        result=[]
        path=[]
        directions=""
        visited=[[0]*n for _ in range(m)]
        
        self.Solve(maze,0,0,m,n,result,path,visited,directions)
        return result
    def Solve(self,maze,row,col,row_size,col_size,result,path,visited,directions):
        if row<0 or row>=row_size or col<0 or col>=col_size:
            return
        if maze[row][col]==0 or visited[row][col]==1:
            return
        if row==row_size-1 and col==col_size-1:
            result.append("".join(path))
            
            return

        
        
        
        visited[row][col]=1

        path.append("D")
        self.Solve(maze,row+1,col,row_size,col_size,result,path,visited,"D")
        path.pop()
        path.append("L")
        self.Solve(maze,row,col-1,row_size,col_size,result,path,visited,"L")
        path.pop()
    
        
        path.append("R")
        self.Solve(maze,row,col+1,row_size,col_size,result,path,visited,"R")
        path.pop()

        path.append("U")
        self.Solve(maze,row-1,col,row_size,col_size,result,path,visited,"U")
        path.pop()
        

        visited[row][col]=0
    
s=Solution()
print(s.RatinMaze([[1, 1, 1, 0, 1], [1, 0, 1, 1, 1], [0, 0, 1, 1, 1], [1, 0, 0, 1, 1], [1, 0, 0, 0, 1]]))
