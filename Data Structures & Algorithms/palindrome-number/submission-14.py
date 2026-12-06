class Solution:
    def isPalindrome(self, x: int) -> bool:

        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        orig = x
        revx = 0

        while revx < x:#12321
            revx = revx * 10 + (x % 10) # 1 12 123
            x = x // 10 # 1232 123 12

        if revx == x or revx // 10 == x:
            return True

        return False
