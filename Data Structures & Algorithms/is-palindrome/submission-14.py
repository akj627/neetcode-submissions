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


    def isAlphaNum(self, ch):
        if ord(ch) - ord('a') >=0 and ord(ch) - ord('a') < 26:
            return True 
    
        if ord(ch) - ord('A') >=0 and ord(ch) - ord('A') < 26:
            return True 

        if ord(ch) - ord('0') >=0 and ord(ch) - ord('0') < 10:
            return True 

        return False
