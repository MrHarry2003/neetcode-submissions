from heapq import heappush, heappop

class MedianFinder:

    def __init__(self):
        self.small = []  # Max heap: smaller half (negative values)
        self.large = []  # Min heap: larger half

    # small (max heap) stores the smaller half; large (min heap) stores the larger half.
    # We maintain small's size equal to or one greater than large, keeping all small 
    # elements <= large elements.
    # Therefore, the median is always at the root(s) of the two heaps.
    def addNum(self, num: int) -> None:
        # Always insert into the smaller half first
        heappush(self.small, -num)

        # Move largest element of smaller half to larger half
        heappush(self.large, -heappop(self.small))

        # Ensure smaller half has equal or one extra element
        if len(self.large) > len(self.small):
            heappush(self.small, -heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])

        return (-self.small[0] + self.large[0]) / 2