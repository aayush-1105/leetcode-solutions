class Solution:
    def findRelativeRanks(self, score: List[int]) -> List[str]:
        import heapq
        heap=[]
        sol=[]
        for i in range (len(score)):
            heapq.heappush(heap,(-score[i],i))
            sol.append("x")
        print(heap)
        for i in range (len(score)):
            temp=heapq.heappop(heap)
            scr=temp[0]
            index=temp[1]
            if i==0:
                sol[index]="Gold Medal"
            elif i==1:
                sol[index]="Silver Medal"
            elif i==2:
                sol[index]="Bronze Medal"
            else:
                sol[index]=str(i+1)
        return sol



        
