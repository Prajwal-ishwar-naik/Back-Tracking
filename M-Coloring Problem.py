import collections
class Solution:
    def MColoringProblem(self,v, edges, m):
        graph=collections.defaultdict(list)
        for i,j in edges:
            graph[i].append(j)
            graph[j].append(i)
        color=[0]*v
        return self.Solve(graph,0,color,m,v)
    def Solve(self,graph,index,color,m,v):
        if index==v:
            return True
        for colors in range(1,m+1):
            if self.isSafe(colors,graph,index,color,m,v):
                color[index]=colors
                self.Solve(graph,index+1,color,m,v)
                color[index]=0
        return False
    def isSafe(self,c,graph,index,color,m,v):
        for n in graph[index]:
            if color[n]==c:
                return False
        return True

    
s=Solution()
print(s.MColoringProblem(3, [[0, 1], [1, 2], [0, 2]],2))