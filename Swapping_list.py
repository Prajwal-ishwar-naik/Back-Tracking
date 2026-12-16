class Solution:
    def findPermutation(self, s: str) -> list[str]:
        # Code here
        
        result=[]
        word_list=list(s)
        self.Solve(word_list,0,result)
        return result
    def Solve(self,word_list,index,result):
        if index==len(word_list):
            result.append("".join(word_list))
        for i in range(index,len(word_list)):
            duplicate=index
            duplicate_idya=not None
            while duplicate<i:
                if word_list[duplicate]==word_list[i]:
                    duplicate_idya=None
                    break
                duplicate+=1
            if duplicate_idya is None:
                continue

            word_list[index],word_list[i]=word_list[i],word_list[index]
            
            self.Solve(word_list,index+1,result)
            word_list[index],word_list[i]=word_list[i],word_list[index]
            


s=Solution()
print(s.findPermutation("AAA"))