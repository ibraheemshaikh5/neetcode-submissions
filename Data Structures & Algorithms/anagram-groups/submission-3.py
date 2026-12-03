class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # hashmap for chars + counts
        # lens need to be the same
        result = defaultdict(list)

        for str in strs:
            letters = [0] * 26  # for each char in a-z
            
            for char in str:
                letters[ord(char) - ord('a')] += 1

            # the char counts is the key and the str is the value
            result[tuple(letters)].append(str)
        
        return list(result.values())