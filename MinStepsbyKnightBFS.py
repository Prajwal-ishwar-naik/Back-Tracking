class Solution:
    def MinStepsbyKnight(self,knightPos: list[int], targetPos: list[int], n: int)->int:
        if knightPos[0]==targetPos[0] and knightPos[1]==targetPos[1]:
            return 0
        MinimumStep=0
        
        visited=[[0]*(n+1) for _ in range(n+1)]
        ans=self.Solve(n+1,n+1,knightPos[0],knightPos[1],targetPos[0],targetPos[1],visited,MinimumStep)
        return ans if ans!=float("inf") else -1
    def Solve(self,row_length,col_length,knight_row,knight_col,target_row,target_col,visited,MinimumStep):
    
        
        if knight_row==target_row and knight_col==target_col:
            return MinimumStep
        if knight_row<=0 or knight_row>=row_length or knight_col<=0 or knight_col>=col_length or visited[knight_row][knight_col]==1:
            return float("inf")
        if visited[knight_row][knight_col]==0:

            visited[knight_row][knight_col]=1
            a1=self.Solve(row_length,col_length,knight_row-1,knight_col-2,target_row,target_col,visited,MinimumStep+1)
            a2=self.Solve(row_length,col_length,knight_row-2,knight_col-1,target_row,target_col,visited,MinimumStep+1)
            a3=self.Solve(row_length,col_length,knight_row+1,knight_col-2,target_row,target_col,visited,MinimumStep+1)
            a4=self.Solve(row_length,col_length,knight_row+2,knight_col-1,target_row,target_col,visited,MinimumStep+1)
            a5=self.Solve(row_length,col_length,knight_row-1,knight_col+2,target_row,target_col,visited,MinimumStep+1)
            a6=self.Solve(row_length,col_length,knight_row-2,knight_col+1,target_row,target_col,visited,MinimumStep+1)
            a7=self.Solve(row_length,col_length,knight_row+1,knight_col+2,target_row,target_col,visited,MinimumStep+1)
            a8=self.Solve(row_length,col_length,knight_row+2,knight_col+1,target_row,target_col,visited,MinimumStep+1)
            visited[knight_row][knight_col]=0
            return min(a1,a2,a3,a4,a5,a6,a7,a8)
        
s=Solution()
print(s.MinStepsbyKnight([1, 3],[5, 1],6))
