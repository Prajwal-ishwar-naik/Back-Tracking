class Solution:
    def __init__(self):
        self.totalQueens=0
    def NQueen(self,n:int):

        queens=["."*n for _ in range(n)]
        result=[]
        leftsiderow=[0]*n
        UpperDiagonal=[0]*(2*n-1)
        LowerDiagonal=[0]*(2*n-1)
        self.Solve(queens,n,0,result,leftsiderow,UpperDiagonal,LowerDiagonal)
        return result
    def Solve(self,queens,n,col,result,leftsiderow,UpperDiagonal,LowerDiagonal):
        if col==n:
            result.append(list(queens))
            self.totalQueens+=1
            return 
        for row in range(n):
            if (leftsiderow[row]==0 and 
                LowerDiagonal[row + col]==0 and UpperDiagonal[n-1 + col-row]==0):
                
                queens[row]=queens[row][:col] + "Q" + queens[row][col+1:]
                leftsiderow[row]=1
                LowerDiagonal[row+col]=1
                UpperDiagonal[n-1+col-row]=1
                '''we cant replace or swap a  single character in a string thats why we used to implement that.....queens[row] means we just replacing the row with the self made row the self made row looks like for eg ["Q..."] this gonna be replaced with ["...."]'''
                self.Solve(queens,n,col+1,result,leftsiderow,UpperDiagonal,LowerDiagonal)
                queens[row]=queens[row][:col]+ "." + queens[row][col+1:]
                leftsiderow[row]=0
                LowerDiagonal[row+col]=0
                UpperDiagonal[n-1+col-row]=0
                #while backtracking we should again make them as 0 because any how we making them as "." right while comming back we should make them too as 0 again which means thats not visited 

                #what does "." means there is no "Q" present there right if there is "Q" that means in the list we make them as 1 if there is no "Q" if only "." is there we should make them as 0 again
s=Solution()
print(s.NQueen(4))