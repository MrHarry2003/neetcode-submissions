class Solution:
    def findMin(self, nums: List[int]) -> int:
        low, high = 0, len(nums)-1
        if(high == 0 or nums[0] < nums[high]): return nums[0]

        while(high >= low):
            mid = low + (high-low)//2 
            mid_num = nums[mid]

            if(mid > 0 and mid_num < nums[mid-1]): return mid_num
            elif(mid_num > nums[high]): low = mid+1
            else: high = mid-1
        
        return -1