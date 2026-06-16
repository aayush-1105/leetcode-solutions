class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        solution=[]
        current=intervals[0]
        for i in range (1,len(intervals)):
            if current[1]>=intervals[i][0]: 
                current.extend(intervals[i])
                current=[min(current),max(current)]
  
            else:
                solution.append(current)
                current=intervals[i]
                if i==len(intervals)-1:
                    solution.append(current)
        if current not in solution:
            solution.append(current)
        solution.sort()
        return solution
                    


