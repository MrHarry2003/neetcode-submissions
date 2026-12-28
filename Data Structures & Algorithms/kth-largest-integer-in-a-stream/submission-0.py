from heapq import heapify, heappush, heappop

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.__heap = [] 
        heapify(self.__heap)

        for num in nums:
            heappush(self.__heap, num) 

        self.__kth_largest = k

    def add(self, val: int) -> int:
        heappush(self.__heap, val)
        
        while len(self.__heap) > self.__kth_largest:
            heappop(self.__heap)

        return self.__heap[0]

