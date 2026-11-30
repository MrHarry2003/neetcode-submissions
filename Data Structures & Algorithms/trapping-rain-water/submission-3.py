class Solution:
    def trap(self, height: List[int]) -> int:
        area = 0
        height_len = len(height)
        if(height_len < 3): return area

        left = 1
        lmax = height[0]
        right = height_len-2
        rmax = height[height_len-1]

        while(right >= left):
            if(rmax > lmax):
                area += max(0, lmax-height[left])
                lmax = max(lmax, height[left])
                left += 1
            else:
                area += max(0, rmax-height[right])
                rmax = max(rmax, height[right])
                right -= 1
        
        return area

                

        