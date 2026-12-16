class Solution:
    def __init__(self):
        self.TotalQueens=0
    def NQueens(self,n:int):
        LeftSide=[0]*n
        
        UpperDiagonal=[0]*(2*n-1)
        LowerDiagonal=[0]*(2*n-1)
        Queen=["."*n for _ in range(n)]
        self.Solve(n,0,Queen,LeftSide,UpperDiagonal,LowerDiagonal) 
        return self.TotalQueens
    def Solve(self,n,ColumnNumber,Queen,LeftSide,UpperDiagonal,LowerDiagonal):
        if ColumnNumber==n:
            self.TotalQueens+=1
            return
        for row in range(n):
            if (
                LeftSide[row]==0 and 
                LowerDiagonal[row+ColumnNumber]==0 and
                UpperDiagonal[n-1+ColumnNumber-row]==0
            ):
                LeftSide[row]=1 
                LowerDiagonal[row+ColumnNumber]=1
                UpperDiagonal[n-1+ColumnNumber-row]=1
                Queen[row]=Queen[row][:ColumnNumber] + "Q" + Queen[row][ColumnNumber+1:]#which gives the new row.. we gonna replace any row with this line 
                self.Solve(n,ColumnNumber+1,Queen,LeftSide,UpperDiagonal,LowerDiagonal)

                Queen[row]=Queen[row][:ColumnNumber] + "." + Queen[row][ColumnNumber+1:]#backtracking line if "Q" is not adjusted like if its facing "Q" in leftside or diagonal would be upper or lower no mater what we cannot place "Q" anywhere there  thats why we gonna backtrack and make changing the previous "Q" place and last "Q" place with "."
                LeftSide[row]=0
                LowerDiagonal[row+ColumnNumber]=0
                '''while placing "Q" we should add 1 in diagnal postion and leftside row postion right.. any how we replacing the "Q" with "." again right that means we can place the "Q" there in further iteration it allows us to place the "Q" ''' 

                UpperDiagonal[n-1+ColumnNumber-row]=0
s=Solution()
print(s.NQueens(4))