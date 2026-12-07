class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low, high = 0, len(nums)-1

        # A rotated sorted array is really two sorted arrays stuck together.
        while(low <= high):
            mid = low+(high-low)//2
            mid_ele = nums[mid]

            if(mid_ele == target): return mid

            if(nums[low] <= mid_ele):
                if(nums[low] > target or target > mid_ele): low = mid+1
                else: high = mid-1
            else:
                if(target < mid_ele or target > nums[high]): high = mid-1
                else: low = mid+1
        
        return -1