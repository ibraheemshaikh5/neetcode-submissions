class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        output = r
        
        # loop this
        while l <= r:
            k = (l + r) // 2
            hours = 0
            
            for pile in piles:
                hours += math.ceil(pile/k)
            
            # move up or down in the range
            if hours <= h:
                output = min(output, k)
                r = k - 1
            elif hours > h:
                l = k + 1
        
        return output
        