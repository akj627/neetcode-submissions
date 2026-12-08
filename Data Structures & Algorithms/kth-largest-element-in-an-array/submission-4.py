class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        import heapq

        pq = []

        for n in nums:
            heapq.heappush(pq, n)
        res = 0
        for i in range(len(nums) - k + 1):
            res = heapq.heappop(pq)

        return res