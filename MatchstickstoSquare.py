class Solution:
    def MatchstickstoSquare(self,matchsticks: list[int])->bool:
        visited=[0]*len(matchsticks)
        return self.Solve(matchsticks,0,0,0,4,matchsticks[-1],visited)
    def Solve(self,matchsticks,index,Sum,NoOfSides,TotalSides,OneSideLength,visited):
        if NoOfSides==TotalSides:
            return True
        for i in range(index,len(matchsticks)):
            if visited[i]==1:
                continue
            if Sum+matchsticks[i]>OneSideLength:
                continue
            Sum+=matchsticks[i]
            visited[i]=1
            if Sum==OneSideLength:
                if self.Solve(matchsticks,0,0,NoOfSides+1,TotalSides,OneSideLength,visited):
                    return True
            else:
                if self.Solve(matchsticks,index+1,Sum,NoOfSides,TotalSides,OneSideLength,visited):
                    return True

            if Sum==0:
                break
        return False


s=Solution()
print(s.MatchstickstoSquare([5,5,5,5,16,4,4,4,4,4,3,3,3,3,4]
))

