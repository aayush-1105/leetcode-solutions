class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        rows=set()
        columns=set()
        for i in range(0,len((matrix))):
            if 0 in matrix[i] :
                rows.add(i)
        for i in range(0,len((matrix))):
            for j in range(0,len(matrix[i])):
                if matrix[i][j]==0:
                    columns.add(j)
        for i in rows:
            for j in range(0,len(matrix[i])):
                matrix[i][j]=0
        for i in columns:
            for j in matrix:
                j[i]=0



