class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        import heapq

        pq = []

        for n in stones:
            heapq.heappush(pq, -n)

        while True:
            if (len(pq) == 0):
                return 0
            one = heapq.heappop(pq)
            if (len(pq) == 0):
                return -one
            two = heapq.heappop(pq)

            if one != two:
                heapq.heappush(pq, one - two)
