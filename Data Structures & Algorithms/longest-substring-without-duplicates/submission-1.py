class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # sliding window
        # keep a set with characters found
        # keep length
        l = 0
        r = 0
        max_length = 0

        char = set()

        while r < len(s):
            if s[r] not in char:
                char.add(s[r])
                r += 1
                max_length = max(max_length, r - l)
            else:
                char.remove(s[l])
                l += 1
        
        return max_length


