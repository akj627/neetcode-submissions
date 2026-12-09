class Solution:
    def mySqrt(self, x: int) -> int:
        n = 0

        while True:
            n2 = n * n
            if n2 == x:
                return n
            if n2 > x:
                return n - 1
            n += 1