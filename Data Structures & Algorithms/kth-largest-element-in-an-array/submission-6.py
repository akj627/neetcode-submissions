class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        import heapq

        pq = []

        for n in nums:
            heapq.heappush(pq, n)
            #  5 4

            if len(pq) > k:
                heapq.heappop(pq)

        return heapq.heappop(pq)