class Solution:
    # Length-prefix encoding
    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for word in strs:
            encoded += f"{len(word)}#{word}"
        return encoded


    def decode(self, s: str) -> List[str]:
        # "3#cat8#elephant"
        i = 0
        results = []
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])
            word = s[j+1 : j + 1 + length]
            results.append(word)

            i = j + 1 + length
        
        return results

