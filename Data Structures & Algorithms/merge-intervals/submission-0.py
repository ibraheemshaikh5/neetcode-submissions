class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # start by sorting the intervals
        # O(nlgn)
        intervals.sort(key = lambda i : i[0]) # sort by start value
        output = [intervals[0]]

        for start, end in intervals[1:]:
            lastEnd = output[-1][1]

            if start <= lastEnd:
                output[-1][1] = max(lastEnd, end)
            else:
                output.append([start, end])
                # [1,5] [7,8]
        
        return output
            # [1,5] [2,4] - keep the largest interval



