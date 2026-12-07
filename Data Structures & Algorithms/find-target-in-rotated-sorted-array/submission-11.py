class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low, high = 0, len(nums)-1

        # A rotated sorted array is really two sorted arrays stuck together.
        # At every iteration, at least one half of the array is guaranteed to be sorted
        while(low <= high):
            mid = low+(high-low)//2
            mid_ele = nums[mid]

            if(mid_ele == target): return mid

            # Checks whether the left half is sorted.
            if(nums[low] <= mid_ele):
                # Target is outside the sorted half
                if(nums[low] > target or target > mid_ele): low = mid+1
                else: high = mid-1
            else:
                # Target is outside the sorted half
                if(target < mid_ele or target > nums[high]): high = mid-1
                else: low = mid+1
        
        return -1