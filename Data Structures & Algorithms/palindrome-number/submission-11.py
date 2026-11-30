class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        revx = 0
#123321
        while revx < x:
            revx = revx * 10 + x % 10 #1 12 123
            x = x // 10 # 12332 1233 123
        
        return revx == x or revx // 10 == x