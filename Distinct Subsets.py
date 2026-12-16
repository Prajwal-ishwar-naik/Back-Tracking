'''SUBSET'''
from typing import List
arr= [1, 2, 3]
class Solution:
    def subset(self,arr:List):
        path=[]
        result=[]
        self.solve(arr,0,path,result)
        return result
        
    def solve(self,arr,index,path,result):
        
        if index==len(arr):
            if result and result[-1]==path:
                return
            
            result.append(list(path))
            return
        
        path.append(arr[index])
        take=self.solve(arr,index+1,path,result)
        path.pop()
        while index+1<len(arr) and arr[index]==arr[index+1]:
            index+=1
        skip=self.solve(arr,index+1,path,result)
s=Solution()
print(s.subset([1,1,2])) 