class Solution:
    def trap(self, height: List[int]) -> int:
        height_len = len(height)
        if(height_len < 3): return 0

        lmax = 0
        rmax = 0 
        lmax_arr = []
        rmax_arr = [0 for i in range(height_len)]
        
        for i in range(height_len):
            lmax = max(lmax, height[i])
            rmax = max(rmax, height[height_len-i-1])
            lmax_arr.append(lmax)
            rmax_arr[height_len-i-1] = rmax
        
        area = 0
        for i in range(height_len):
            area += min(lmax_arr[i], rmax_arr[i])-height[i]
        
        return area
                

        