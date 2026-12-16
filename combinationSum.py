from typing import List
class Solution:
    def combinationSum(self,candidates:List,target:int)->List:
        path=[]
        result=[]
       
        
        self.Solve(candidates,0,target,path,result,0)
        return result
    def Solve(self,candidates,index,target,path,result,Sum):
        if index==len(candidates):
            return

        
        if Sum==target:
            result.append(list(path))
            return 
        if Sum>target:
            return
        path.append(candidates[index])
        take=self.Solve(candidates,index,target,path,result,Sum+candidates[index])
        path.pop()
        skip=self.Solve(candidates,index+1,target,path,result,Sum)
        


        
s=Solution()

print(s.combinationSum([2,3,5],8))