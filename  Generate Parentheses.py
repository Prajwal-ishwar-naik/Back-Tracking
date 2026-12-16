from typing import List
class Solution:
    def  GenerateParentheses(self,n:int)->List:
        result=[]
        path=[]
        self.Solve(n,0,0,0,path,result)
        return result
    def Solve(self,n,index,open_bracket,close_bracket,path,result):
        if index==n*2:
            result.append("".join(path))
            return
        if open_bracket<n:
            path.append("(")
            self.Solve(n,index+1,open_bracket+1,close_bracket,path,result)
            path.pop()
        if open_bracket>close_bracket:
            path.append(")")
            self.Solve(n,index+1,open_bracket,close_bracket+1,path,result)
            path.pop()
s=Solution()
print(s.GenerateParentheses(5))


