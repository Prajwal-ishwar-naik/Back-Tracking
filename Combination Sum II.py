from typing import List
'''[
[1,1,6],
[1,2,5],
[1,7],
[2,6]
]'''
class Solution:
    def combinationSum(self,candidates:List,target:int)->List:
        path=[]
        result=[]
        candidates.sort()
        # candidates.sort()
        self.Solve(candidates,0,target,path,result,0)
        return result
    def Solve(self,candidates,index,target,path,result,Sum):
        if Sum==target:
            result.append(list(path))
            return 
        if index==len(candidates):
            return
        
        if Sum>target:
            return
        path.append(candidates[index])
        take=self.Solve(candidates,index+1,target,path,result,Sum+candidates[index])
        path.pop()
        '''ಇದರ ಮುಖ್ಯ ಉದ್ದೇಶ ಏನಂದ್ರೆ: "ನಾವು ಒಮ್ಮೆ ಒಂದು ಸಂಖ್ಯೆಯನ್ನು ಬೇಡ ಅಂತ ತಿರಸ್ಕರಿಸಿದ ಮೇಲೆ  ಅದೇ ತರಹದ ನಕಲಿ  ಸಂಖ್ಯೆಗಳು ಮುಂದೆ ಎಷ್ಟೇ ಇದ್ದರೂ, ಅವುಗಳ ಜೊತೆ ಮತ್ತೆ ಸಂಸಾರ ಮಾಡೋಕೆ ಹೋಗಬಾರದು!"'''
        while index +1<len(candidates) and candidates[index]==candidates[index+1]:
            index+=1
        skip=self.Solve(candidates,index+1,target,path,result,Sum)
s=Solution()
print(s.combinationSum( [10,1,2,7,6,1,5],8))
