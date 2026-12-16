class Solution:
    def ExpressionAddOperators(self,num:str,target):
        path=[]
        result=[]
        self.Solve(num,0,0,0,path,result,target)
        return result
    def Solve(self,num:str,index:int,Sum:int,prev,path:list,result:list,target):
        if index==len(num) :
            if  Sum==target:
                result.append("".join(path))
                return

        for i in range(index,len(num)):
            if i>index and num[index]=="0":
                break

            string_val=num[index:i+1]
            number=int(string_val)

            if index==0:
                path.append(string_val)
                NewSum=number
                NewPrev=number
                self.Solve(num,i+1,number,NewPrev,path,result,target)
                path.pop()
            else:
                path.append("+")
                path.append(string_val)
                NewSum=Sum+number
                NewPrev=number  
                self.Solve(num,i+1,NewSum,NewPrev,path,result,target)
                path.pop()
                path.pop()

                path.append("-")
                path.append(string_val)
                NewSum=Sum-number
                NewPrev=-number
                self.Solve(num,i+1,NewSum,NewPrev,path,result,target)
                path.pop()
                path.pop()


                path.append("*")
                path.append(string_val)
                NewSum=Sum-prev+(prev*number)
                NewPrev=prev*number
                self.Solve(num,i+1,NewSum,NewPrev,path,result,target)
                path.pop()
                path.pop()


            
            
        
s=Solution()
print(s.ExpressionAddOperators("232",8))