class Solution:
    def isValid(self, s: str) -> bool:
        # stack 
        stack = []

        pairs = {'(': ')', '{': '}', '[': ']'}

        for char in s:
            if char in pairs:
                stack.append(pairs[char])
            elif stack and stack[-1] == char:
                stack.pop()
            else:
                return False

        if not stack:
            return True
        else:
            return False