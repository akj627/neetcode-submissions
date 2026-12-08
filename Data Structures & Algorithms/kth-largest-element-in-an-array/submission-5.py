class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        import heapq

        pq = []

        for n in nums:
            heapq.heappush(pq, n)
            if len(pq) > k:
                heapq.heappop(pq)
        res = heapq.heappop(pq)

        return res