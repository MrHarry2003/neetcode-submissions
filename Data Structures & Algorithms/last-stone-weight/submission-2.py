from heapq import heapify, heappush, heappop

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # Max heap - store the negatives of the number and convert them back when popped
        heap = [-weight for weight in stones]
        heapify(heap)

        while(len(heap) > 1):
            max1 = -heappop(heap)
            max2 = -heappop(heap)

            remaining_weight = max1-max2
            if remaining_weight:
                heappush(heap, -remaining_weight)

        return 0 if not heap else -heap.pop()
