'''board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"'''
from typing import List
class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        row=len(board)
        col=len(board[0])
        visited=[[0]*col for _ in range(row)]
        for r in range(row):
            for c in range(col):
                
                if self.Solve(board,word,row,col,0,visited,r,c)==True:
                    return True
        return False
    def Solve(self,board,word,row,col,index,visited,r,c):
        if len(word)==index:
            return True
        if r<0 or r>=row or c<0 or c>=col or visited[r][c]==1:
            return
        if board[r][c]!=word[index]:
            return False
        if board[r][c]==word[index] and visited[r][c]==0:
            visited[r][c]=1
            
            if self.Solve(board,word,row,col,index+1,visited,r+1,c):
                return True
            if self.Solve(board,word,row,col,index+1,visited,r-1,c):
                return True
            if self.Solve(board,word,row,col,index+1,visited,r,c+1):
                return True
            if self.Solve(board,word,row,col,index+1,visited,r,c-1):
                return True
            visited[r][c]=0
        return False
            
s=Solution()
print(s.exist([["C","A","A"],["A","A","A"],["B","C","D"]],"AAB"))