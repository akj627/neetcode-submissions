class Solution:
    def isPalindrome(self, x: int) -> bool:

        if x < 0:
            return False
        orig = x
        revx = 0

        while x > 0:
            revx = revx * 10 + (x % 10) # 32
            x = x // 10 # 12, 1

        return revx == orig
