class Solution:
    # For n length array of numbers, if n is odd the median is 
    # n/2th highest element else (nth + (n-1)th)/2 
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if(len(nums2) == 0): return self.find_median(nums1)
        if(len(nums1) == 0): return self.find_median(nums2)

        if(len(nums1) == 1 and len(nums2) == 1 ): 
            return self.find_median([nums1[0],nums2[0]])

        total = len(nums1)+len(nums2)
        half = total//2

        # Assume this as number of elements in partition of left array from one array
        # then we have half-partion_left in from other array in the left partition
        partion_left = 0 
        smaller_list, larger_list = [], []

        if(len(nums1) > len(nums2)):
            smaller_list = nums2
            larger_list = nums1
        else:
            smaller_list = nums1
            larger_list = nums2
        
        start, end = 0, len(smaller_list)-1
        border_pl, border_pr = -1, -1
        partition_s = -1
        while(start <= end):
            mid = start+(end-start)//2
            sm_mid = smaller_list[mid]
            idx_lg = half-mid-2
            lg_ele = larger_list[idx_lg]

            if(sm_mid <= larger_list[idx_lg+1] and idx_lg >= 0 and (mid+1 >= len(smaller_list) or smaller_list[mid+1] >= lg_ele)):
                partition_s = mid
                border_pl = max(lg_ele, sm_mid)
                border_pr = larger_list[idx_lg+1]
                if(mid+1 < len(smaller_list)):
                    border_pr = min(smaller_list[mid+1],larger_list[idx_lg+1])
                print('mid==valid',border_pl,border_pr)
                break
            
            if(mid == 0 or idx_lg < 0):
                if(len(nums1) == len(nums2)):
                    border_pl = nums1[len(nums1)-1]
                    border_pr = nums2[0]
                    print('mid == 0',border_pl,border_pr)
                else:
                    border_pl = larger_list[half-1]
                    border_pr = min(smaller_list[0],larger_list[half])
                break
            
            if(sm_mid > larger_list[idx_lg+1]): end = mid-1
            else: start = mid+1
        
        print('end', border_pl,border_pr)
        return border_pr if total%2 == 1 else self.find_median([border_pl,border_pr])
        
    def find_median(self, sorted_nums):
        n = len(sorted_nums)
        mid = n // 2

        if n % 2 == 1:
            return sorted_nums[mid]

        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2

        