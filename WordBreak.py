'''s = "catsanddog", wordDict = ["cat","cats","and","sand","dog"]'''
class Solution:
    def WordBreak(self,s,wordDict):
        HashSet=set(wordDict)
        path=[]
        result=[]
        self.Solve(s,HashSet,0,path,result)
        return result
    def Solve(self,s,HashSet,index,path,result):
        if index==len(s):
            result.append("".join(path))
            return
        for i in range(index,len(s)):
            word=s[index:i+1]
            if word in HashSet:
                path.append(word)
                self.Solve(s,HashSet,i+1,path,result)
                path.pop()
s=Solution()
print(s.WordBreak("catsandog",["cats","dog","sand","and","cat"]))

# p=["cat","cats","and","sand","dog"]
# wordList=sorted(p, key=lambda x: len(x),reverse=True)
# print(wordList)

