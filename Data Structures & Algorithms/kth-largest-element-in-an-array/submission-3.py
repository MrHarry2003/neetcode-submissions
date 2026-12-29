from heapq import heappush, heappop
import random

class Solution:
    # Quicksort implementation
    def findKthLargest(self, nums: List[int], k: int) -> int:
        low, high = 0, len(nums)-1
        target_idx = len(nums)-k

        while(low >= 0 and high < len(nums)):
            pivot_idx = self.partition(nums, low, high)

            if pivot_idx == target_idx:
                return nums[pivot_idx]
            elif pivot_idx < target_idx:
                low, high = pivot_idx+1, high
            else:
                low, high = low, pivot_idx-1

        return -1
    
    def partition(self, nums: List[int], low: int, high: int) -> int:
        smaller_idx = low
        # Random pivot element
        pivot_index = random.randint(low, high)
        nums[pivot_index], nums[high] = nums[high], nums[pivot_index]
        pivot = nums[high]

        for i in range(low, high):
            if nums[i] < pivot:
                nums[i], nums[smaller_idx] = nums[smaller_idx], nums[i]
                smaller_idx += 1

        # Move pivot to its correct place now
        nums[high], nums[smaller_idx] = nums[smaller_idx], nums[high]
        return smaller_idx # Return the index of pivot element