from typing import List
class Solution:
    def PalindromePartitioning(self,s:str):
        path=[]
        result=[]
        self.Solve(s,0,path,result)
        return result
    def Solve(self,s:str,index:int,path:List,result:List):
        if index==len(s):
            result.append(list(path))
        for i in range(index,len(s)):
            substring=s[index:i+1]
            if substring==substring[::-1]:
                path.append(substring)
                self.Solve(s,i+1,path,result)
                path.pop()

s=Solution()
print(s.PalindromePartitioning("aab"))