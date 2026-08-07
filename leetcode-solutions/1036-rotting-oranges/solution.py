class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if len(grid)==1:
            if 2 not in grid[0] and 1 not in grid[0]:
                return 0
            if 2 not in grid[0] and 1 in grid[0]:return -1
            if 1 not in grid[0]:return 0
            if max(grid[0])==1 :return -1
        from collections import deque
        q=deque()
        y=True
        m=-1
        n=-1
        fresh=0
        
        for i in grid:
            m+=1
            n=-1
            for j in i:
                n+=1
                if grid[m][n]==2:
                    q.append([m,n])
                elif grid[m][n]==1:
                    fresh+=1
        m=len(grid)
        rotten=len(q)
        if rotten ==0 :return -1
        time=-1
        if fresh ==0:return 0
        while len(q)>0:   
            for i in range(len(q)):
                print("Before:",q,time,fresh,rotten,m,n)
                temp=q.popleft()
                x=temp[0]
                y=temp[1]
                
                if x<m and y+1<len(grid[x]) and x>=0 and y>=0 and grid[x][y+1]==1:
                    fresh-=1
                    q.append([x,y+1])
                    grid[x][y+1]=2
                if x<m and y<len(grid[x]) and x>=0 and y>=1 and grid[x][y-1]==1:
                    fresh-=1
                    q.append([x,y-1])
                    grid[x][y-1]=2
                if x+1<m and y<=len(grid[x])-1 and x>=0 and y>=0 and grid[x+1][y]==1:
                    fresh-=1
                    q.append([x+1,y])
                    grid[x+1][y]=2
                if x-1<m and y<=len(grid[x])-1 and x>=1 and y>=0 and grid[x-1][y]==1:
                    fresh-=1
                    q.append([x-1,y])
                    grid[x-1][y]=2
            time+=1
            print("After:",q,time,fresh,rotten)
        if fresh==0:return time
        else:return -1
            



            


        
