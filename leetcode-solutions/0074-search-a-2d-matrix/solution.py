class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        t=0
        f=0
        for i in matrix:
            if target in i :
                t+=1
            else:
                f+=1
        if t>0:
            return True
        else:
            return False
