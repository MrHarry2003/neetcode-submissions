class Solution:
    def maxArea(self, heights: List[int]) -> int:
        result = 0
        start = 0
        end = len(heights)-1

        while(end > start):
            st_height = heights[start]
            end_height = heights[end]
            min_height = min(st_height, end_height)
            area = min_height*(end-start)
            result = max(result, area)

            if(st_height < end_height): start += 1
            else: end -= 1

        return result