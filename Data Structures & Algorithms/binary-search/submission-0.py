class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low, high = 0, len(nums)-1

        while(low <= high):
            mid = low + (high-low)//2 # Avoids overflow
            mid_ele = nums[mid]

            if(mid_ele == target): return mid
            elif(mid_ele < target): low = mid+1
            else: high = mid-1

        return -1