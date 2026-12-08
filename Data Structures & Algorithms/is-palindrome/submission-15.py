class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:
            while l < r and not self.isAlphaNum(s[l]):
                l += 1
            while l < r and not self.isAlphaNum(s[r]):
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            
            l += 1
            r -= 1

        return True

    def isAlphaNum(self, ch) -> bool:
        if ((0 <= ord(ch) - ord('a') < 26)
            or (0 <= ord(ch) - ord('A') < 26)
            or (0 <= ord(ch) - ord('0') < 10)):
            return True
        return False