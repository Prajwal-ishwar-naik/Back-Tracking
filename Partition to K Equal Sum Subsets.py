'''Partition to K Equal Sum Subsets'''
class Solution:
    def PartitiontoKEqualSumSubsets(self, nums: list[int], k: int)-> bool:
        total_sum=sum(nums)
        if total_sum%k!=0 or max(nums)>total_sum//k:
            return False
        MaxSum=total_sum//k
        sorted_nums=sorted(nums,reverse=True)
        visited=[False]*len(nums)
        return self.Solve(sorted_nums,0,0,0,MaxSum,k,visited)
    def Solve(self,nums,index,Sum,NoOfSubsets,MaxSum,k,visited):
        if k==NoOfSubsets:
            return True
        for i in range(index,len(nums)):
            
            if visited[i]:
                continue
            if Sum+nums[i]>MaxSum:
                continue
            Sum+=nums[i]
            visited[i]=True
            if Sum==MaxSum:
                if self.Solve(nums,index,0,NoOfSubsets+1,MaxSum,k,visited):
                    return True
            else:

                if self.Solve(nums,i+1,Sum,NoOfSubsets,MaxSum,k,visited):
                    return True
            visited[i]=False
            Sum-=nums[i]
        return False
            
s=Solution()
print(s.PartitiontoKEqualSumSubsets([1,1,1,1,2,2,2,2],4))