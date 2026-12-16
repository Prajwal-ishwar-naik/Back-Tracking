'''["255.255.11.135","255.255.111.35"]'''
class Solution:
    def  RestoreIPAddresses(self,s:str):
        path=[]
        result=[]
        self.Solve(s,0,0,path,result)
        return result
    def Solve(self,s,index,dot_count,path,result):
        if index==len(s) and dot_count==4:

            result.append(".".join(path))
            return
        if dot_count<4 and len(s)==index:
            return
        for i in range(index,min(index+3,len(s))):
                
            number=s[index:i+1]
            if len(number)>1 and number[0]=="0":
                continue

            if 0<=int(number)<=255:
                path.append(number)
                
                self.Solve(s,i+1,dot_count+1,path,result)
                path.pop()
s=Solution()
print(s.RestoreIPAddresses("25525511135"))