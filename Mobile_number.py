class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        freq={
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxys"
        }
        
        result=[]
        path=[]
        self.Solve(digits,0,freq,path,result)
        return result
    def Solve(self,digits,index,freq,path,result):
        if index==len(digits):
            result.append("".join(path))
            return
        current=digits[index]
        letters=freq[current]
        for char in letters:
            path.append(char)
            self.Solve(digits,index+1,freq,path,result)
            path.pop()
        
            
s=Solution()
print(s.letterCombinations("349"))

