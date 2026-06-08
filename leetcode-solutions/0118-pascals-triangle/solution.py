class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        if numRows==1:
            L=[[1]]
            return L 
        elif numRows==2:
            L=[[1],[1,1]]
            return L
        elif numRows==3:
            L=[[1],[1,1],[1,2,1]]
            return L
        else:
            L=[[1],[1,1],[1,2,1]]
            for i in range (4,numRows+1):
                L_prev=[]
                L_prev.append(0)
                L_prev.extend(L[-1])
                L_prev.append(0)
                new=[]
                for i in range (0,len(L_prev)-1):
                    new.append(L_prev[i]+L_prev[i+1])
                L.append(new)
            
        return L
