class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        output = []

        for i in range(len(intervals)):
            # add remaining intervals
            if newInterval[1] < intervals[i][0]: 
                output.append(newInterval)
                return output + intervals[i:]
            # add intervals before newInterval
            elif newInterval[0] > intervals[i][-1]:
                output.append(intervals[i])
            else:
                # add newInterval or merge (keep merging until no overlap)
                newInterval = [min(newInterval[0], intervals[i][0]),
                max(newInterval[1], intervals[i][1])]
        
        output.append(newInterval)
        
        return output
