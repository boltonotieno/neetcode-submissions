class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:        
        groups = {}

        for word in strs:
            count = [0] * 26
            for char in word:
                index = ord(char) - ord("a")
                count[index] += 1
            key = tuple(count)
            groups.setdefault(key, []).append(word)
        return list(groups.values())    

    def groupAnagrams_sort(self, strs: List[str]) -> List[List[str]]:        
        seen = {}

        for word in strs:
            word_sorted = tuple(sorted(word))
            seen.setdefault(word_sorted, []).append(word)

        return list(seen.values())      