from heapq import heappush, heappop

class MedianFinder:

    def __init__(self):
        self.heap = [] # Min heap
        self.rest_heap = [] # Max heap
        self.total_elements = 0 # Count of all elements

    def addNum(self, num: int) -> None:
        self.total_elements += 1

        # Till 3 elements add as it is
        if self.total_elements < 3:
            heappush(self.heap, num)
            return
        # After 5 total elements - adding window 
        # Increment size by 1 of heap when total_elements is even
        elif self.total_elements > 3 and self.total_elements%2 == 0:
            if self.rest_heap and -self.rest_heap[0] > num:
                heappush(self.heap, -heappop(self.rest_heap))
                heappush(self.rest_heap, -num)
            else:
                heappush(self.heap, num)
        else:
            if self.heap[0] < num:
                heappush(self.rest_heap, -heappop(self.heap))
                heappush(self.heap, num)
            else:
                heappush(self.rest_heap, -num)
            

    def findMedian(self) -> float:
        if self.total_elements % 2:
            return self.heap[0]

        second_smallest = min(
            self.heap[1],
            self.heap[2] if len(self.heap) > 2 else float('inf')
        )

        return (self.heap[0] + second_smallest) / 2
        