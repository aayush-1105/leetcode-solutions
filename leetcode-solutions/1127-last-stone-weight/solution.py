class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        import heapq
        heap=[]
        for i in stones:
            heapq.heappush(heap,-i)
        while len(heap)>1:
            print(len(heap))
            y=heapq.heappop(heap)
            x=heapq.heappop(heap)
            print(x,y)
            if x !=y:
                y=y-x
                heapq.heappush(heap,y)
        if len(heap)==0:
            return 0
        return -heap[0]
