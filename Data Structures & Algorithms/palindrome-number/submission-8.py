class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        revx = 0
        num = x

        while x != 0:
            revx = revx * 10 + x % 10 #3 32
            x = x // 10 #12 1
        
        return revx == num
