class Solution:
    def isHappy(self, n: int) -> bool:
        mag = set()
        digSum = n

        while digSum != 1:
            print(f"before {digSum}")
            digSum = self.getSq(digSum)
            print(f"after {digSum}")
            if digSum in mag:
                return False
            else:
                mag.add(digSum)

        return True
    
    def getSq(self, n):
        digSum = 0
        while n != 0:
            digSum += (n % 10) ** 2
            n = n // 10
        return digSum
