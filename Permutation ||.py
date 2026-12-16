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
            duplicate=index
            is_duplicate=False
            while duplicate<i:
                if nums[duplicate]==nums[i]:
                    is_duplicate=True
                    break 
                duplicate+=1
            if is_duplicate:
                continue
            
            nums[index],nums[i]=nums[i],nums[index]
            self.Solve(nums,index+1,result)
            nums[index],nums[i]=nums[i],nums[index]
s=Solution()
print(s.Permutations([8, 2, 1, 10]))
