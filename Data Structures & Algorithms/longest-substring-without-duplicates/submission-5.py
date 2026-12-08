class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dstr = {}
        l = 0
        lon = 0
        for i, ch in enumerate(s):
            if ch in dstr:
                l = max(l, dstr[ch] + 1)
            dstr[ch] = i
            lon = max(lon, i - l + 1)

        return lon
        
