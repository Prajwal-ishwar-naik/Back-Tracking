class TreeNode:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
class Solution:
    def allPossibleFBT(self, n: int) -> list[TreeNode]:
        if n%2==0:
            return []
        memo={}

        return self.Solve(n,memo)        
    def Solve(self,n:int,memo):
        if n==1:
            return [TreeNode(0)]
        if n in memo:
            return memo[n]
        
        result=[]
        for left_node in range(1,n,2):
            right_node=n-1-left_node
            left_tree=self.Solve(left_node,memo)
            right_tree=self.Solve(right_node,memo)
            
            for l in left_tree:
                for r in right_tree:
                    root=TreeNode(0)
                    root.left=l
                    root.right=r
                    result.append(root)
        memo[n]=result
        return result
s=Solution()
print(s.allPossibleFBT(7))