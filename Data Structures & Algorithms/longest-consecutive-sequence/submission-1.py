class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest_streak = 0

        for num in num_set:
            streak = 0
            start = None

            if num-1 not in num_set:
                streak = 1
                start = num
                start += 1

            while start in num_set:
                streak += 1
                start += 1

            longest_streak = max(streak, longest_streak)
            
        return longest_streak
        