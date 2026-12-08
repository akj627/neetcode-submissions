class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        lo = 0
        lenth = 0

        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[lo])
                lo += 1
            
            seen.add(s[r])
            lenth = max(lenth, r - lo + 1)
        
        return lenth
        '''
        dstr = {}
        l = 0
        lon = 0
        for i, ch in enumerate(s):
            if ch in dstr:
                l = max(l, dstr[ch] + 1)
            dstr[ch] = i
            lon = max(lon, i - l + 1)

        return lon
        '''
