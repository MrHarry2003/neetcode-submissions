class Solution:
    # Intuition: For each bar, we want to know how far it can stretch left and right 
    # before bumping into a shorter bar.
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        if(not n): return 0

        stack = []
        left_most = [-1] * n # Left most smaller element stored per index
        for i in range(n):
            height = heights[i]
            # If the current element is the smallest then it will stretch till the start 
            while stack and height <= heights[stack[-1]]:
                stack.pop()
            
            if stack: left_most[i] = stack[-1]
            stack.append(i)
        
        stack = []
        right_most = [n] * n # Right most smaller element stored per index
        for i in range(n-1, -1, -1):
            height = heights[i]
            # If the current element is the smallest then it will stretch till the end
            while stack and height <= heights[stack[-1]]:
                stack.pop()
            
            if stack: right_most[i] = stack[-1]
            stack.append(i)
        
        max_area = 0
        for i in range(n):
            left_most[i] += 1
            right_most[i] -= 1
            max_area = max(max_area, heights[i]*(right_most[i]-left_most[i]+1))
        
        return max_area