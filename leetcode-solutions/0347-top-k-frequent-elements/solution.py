class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        import heapq
        heap=[]
        d=dict()
        sol=[]
        for i in nums:
            if i in d.keys():
                d[i]+=1
            else:
                d[i]=1
        for no,count in d.items():
            heapq.heappush(heap,(count,no))
            if len(heap)>k:

                heapq.heappop(heap)
        for i in range(k):
            sol.append(heapq.heappop(heap)[1])
        return sol

