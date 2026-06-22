class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        count=0
        #Creating list
        L = []
        for i in range (m+1):
            row=[]
            for j in range(n+1):
                row.append(0)
            L.append(row)
        L[m-1][n-1]=1
        for i in range (-2,-m-2,-1):
            for j in range (-2,-n-2,-1):
                print("i:",i,"j:",j)
                if L[i][j]==1:
                    count=max(L[i][j],count)
                    pass
                else:
                    L[i][j]=L[i][j+1]+L[i+1][j]
                    count=max(L[i][j],count)
        print(L)
        return count
                
        
