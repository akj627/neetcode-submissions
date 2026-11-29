class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        ln = len(digits)

        for i in range(ln - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0

        res = [0] * (ln + 1)
        res[0] = 1
        return res