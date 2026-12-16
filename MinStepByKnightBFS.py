from collections import deque
class Solution:
    def MinStepsbyKnight(self,knightPos: list[int], targetPos: list[int], n: int)->int:
        if knightPos[0]==targetPos[0] and knightPos[1]==targetPos[1]:
            return 0
        MinimumStep=0
        q=deque()
        q.append((knightPos[0],knightPos[1],MinimumStep)) #we cant append multiple values at once in queue
        visited=[[0]*(n+1) for _ in range(n+1)]
        visited[knightPos[0]][knightPos[1]]=1
        directions=[(-1,-2),(-2,-1),(1,-2),(2,-1),(-1,2),(-2,1),(1,2),(2,1)]
        answer=self.Solve(n+1,n+1,knightPos[0],knightPos[1],targetPos[0],targetPos[1],visited,MinimumStep,q,directions)
        return answer if answer!=float("inf") else -1
    def Solve(self,row_length,col_length,knight_row,knight_col,target_row,target_col,visited,MinimumStep,q,directions):
        while q:
            pop_row,pop_col,minimum_one=q.popleft()
            for r,c in directions:
                nr,nc=pop_row+r,pop_col+c
                if nr==target_row and nc==target_col:
                    return minimum_one+1
                if nr<0 or nr>=row_length or nc<=0 or nc>col_length or visited[nr][nc]==1:
                    continue
                if visited[nr][nc]==0:
                    visited[nr][nc]=1
                    q.append((nr,nc,minimum_one+1))
        return float("inf")

        
s=Solution()
print(s.MinStepsbyKnightBFS(3, 3, 1, 1, 2, 3))
