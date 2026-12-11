class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        count = [0] * 26

        for char in s:
            count[ord(char) - ord("a")] += 1

        for char in t:
            count[ord(char) - ord("a")] -= 1

        return all(c == 0 for c in count)

    def isAnagram_double_hash(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        s_count = {}
        for char in s:
            s_count[char] = s_count.get(char, 0) + 1
        
        t_count = {}
        for char in t:
            t_count[char] = t_count.get(char, 0) + 1

        
        for char, count in s_count.items():
            if char not in t_count or t_count[char] != count:
                return False
        return True

    def isAnagram_double_hash_v2(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_count = {}
        for char in s:
            s_count[char] = s_count.get(char, 0) + 1
        
        t_count = {}
        for char in t:
            t_count[char] = t_count.get(char, 0) + 1

        return s_count == t_count

    def isAnagram_single_hash(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count = {}
        for char in s:
            s_count[char] = s_count.get(char, 0) + 1
        
        for char in t:
            if char not in count:
                return False
            count[char] -= 1
            if count[char] < 0:
                return False
        return True

    def isAnagram_counter(self, s: str, t: str) -> bool:
        from collections import Counter
        return Counter(s) == Counter(t)

    
    def isAnagram_sorted(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)