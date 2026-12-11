class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]

        for n in nums:
            temp = res[:]
            for item in temp:
                res.append(item+ [n])

        return res