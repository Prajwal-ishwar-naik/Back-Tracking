from typing import List
class Solution:
    def Permutations(self,nums:List):
        result=[]
        self.Solve(nums,0,result)
        return result
    def Solve(self,nums,index,result):
        if index==len(nums):
            result.append(list(nums))
            return
        for i in range(index,len(nums)):
            nums[i],nums[index]=nums[index],nums[i]
            self.Solve(nums,index+1,result)
            nums[i],nums[index]=nums[index],nums[i]



s=Solution()
print(s.Permutations([1,2,3]

))
