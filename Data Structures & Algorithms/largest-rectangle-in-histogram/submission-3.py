class Solution:
    # Intuition: how wide a bar can stretch while still being the shortest 
    # bar in that rectangle..
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        if(not n): return 0

        # We keep a stack of indices where the bar heights are in increasing order.
        stack = []
        max_area = 0
        # To make sure every bar eventually gets popped and processed
        # We run the loop one extra step
        for i in range(n+1):
            # see a shorter bar, then top of the stack can’t extend further to the right
            while(stack and (i==n or heights[stack[-1]] > heights[i])):
                height = heights[stack.pop()]
                # width goes from the new top of stack + 1 up to the current index − 1.
                width = i if not stack else i-stack[-1]-1
                max_area = max(max_area, height*width)
            stack.append(i)
        
        return max_area