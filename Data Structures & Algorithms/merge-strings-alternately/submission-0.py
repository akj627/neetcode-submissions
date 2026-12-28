class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        lw1 = len(word1)
        lw2 = len(word2)

        i, j = 0, 0
        res = ""
        
        while i < lw1 or j < lw2:
            if i < lw1:
                res += word1[i]
                i += 1
            if j < lw2:
                res += word2[j]
                j += 1

        return res
