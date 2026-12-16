from typing import List
import heapq
class Solution:
    def LastStone(self,nums:List):
        self.botom_up_approach(nums)
        Heap=[]
        for i in range(len(nums)):
            heapq.heappush(Heap,-nums[i])
        while len(Heap)>1:
            x=-heapq.heappop(Heap)
            y=-heapq.heappop(Heap)
            if x!=y:
                heapq.heappush(Heap,-(y-x))
        return Heap[0] if len(Heap)>0 else 0
    def botom_up_approach(self,nums:List):
        n=len(nums)
        mid=n//2-1
        for i in range(mid,-1,-1):
            self.Heapify(nums,i)
    def Heapify(self,nums,i):
        n=len(nums)
        while True:
            left=2*i+1
            right=2*i+2
            greater=i
            if left<n and nums[left]>nums[greater]:
                greater=left
            if right<n and nums[right]>nums[greater]:
                greater=right
            if greater==i:
                break
            nums[greater],nums[i]=nums[i],nums[greater]
            i=greater

s=Solution()
print(s.LastStone([0]))

