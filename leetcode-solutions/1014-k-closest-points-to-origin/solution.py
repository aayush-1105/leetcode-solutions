class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        import heapq
        heap=[]
        heapq.heapify(heap)
        sol=[]
        for i in points:
            dist=(i[0]**2+i[1]**2)**0.5
            heapq.heappush(heap,(-dist,i))
            while len(heap)>k:
                heapq.heappop(heap)
        while heap:
            sol.append(heapq.heappop(heap)[1])
        return sol

        
