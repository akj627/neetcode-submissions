class Solution:
    def longestPalindrome(self, s: str) -> str:
        l, r = 0,0
        res = s[0]
        for i in range(1, len(s)):
            res = self.findPalin(i - 1, i, s, res)
            res = self.findPalin(i, i, s, res)        
        return res

    def findPalin(self, l, r, s, res) -> str:
        maxreslen = len(res)
        while l >= 0 and r <= len(s) - 1:
            if s[l] == s[r]:
                if r - l + 1 > maxreslen:
                    res = s[l:r+1]
                    maxreslen = r - l + 1
            else:
                break
            l -= 1
            r += 1
        return res
