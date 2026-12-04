class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # Build a Deque for storing indices of element in decreasing order
        dq = deque()
        result = []

        for i, num in enumerate(nums):
            # Remove the index which are out of window size
            if dq and i-k+1 > dq[0]:
                dq.popleft()
            
            # Remove smaller elements from the back (they will never be the max)
            while dq and nums[dq[-1]] < num:
                dq.pop()
            
            dq.append(i)
            if(i >= k-1):
                result.append(nums[dq[0]])
        
        return result

