class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        dana = {}

        for ch in s:
            dana[ch] = dana.get(ch, 0) + 1

        for ch in t:
            if ch not in dana.keys():
                return False

            if dana[ch] == 0:
                return False

            dana[ch] -= 1

        return True