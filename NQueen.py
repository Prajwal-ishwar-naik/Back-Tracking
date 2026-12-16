

'''Time complexity is O(N!) why coz when we have fresh new board and in the first column we can place anywhere we want that means we wil be having N chances to place the first queen after in the second column we wil be having N-1 chances and in the 3rd column will be having the N-2 chances as continues that indicates N!'''
class Solution:
    def NQueen(self,n:int):
        queens=["."*n for _ in range(n)]
        result=[]
        self.Solve(queens,n,0,result)
        return result
    def Solve(self,queens,n,col,result):
        if col==n:
            result.append(list(queens))
            return 
        for row in range(n):
            if self.SafePlace(queens,row,col,n):
                queens[row]=queens[row][:col] + "Q" + queens[row][col+1:]
                '''we cant replace or swap a  single character in a string thats why we used to implement that.....queens[row] means we just replacing the row with the self made row the self made row looks like for eg ["Q..."] this gonna be replaced with ["...."]'''
                self.Solve(queens,n,col+1,result)
                queens[row]=queens[row][:col]+ "." + queens[row][col+1:]

    def SafePlace(self,queens,row,col,n):
        duplicate_row=row
        duplicate_col=col
        while row>=0 and col>=0:
            if queens[row][col]=="Q":
                return False
            row-=1
            col-=1

        row=duplicate_row
        col=duplicate_col
        while col>=0:
            if queens[row][col]=="Q":
                return False
        
            col-=1
        row=duplicate_row
        col=duplicate_col
        while row<n and col>=0:
            if queens[row][col]=="Q":
                return False
            row+=1
            col-=1
        return True
    

s=Solution()
print(s.NQueen(4))


