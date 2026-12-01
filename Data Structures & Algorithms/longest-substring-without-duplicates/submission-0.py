class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        max_len = 0
        start_idx = 0

        for i, ch in enumerate(s):
            if ch in seen and start_idx <= seen[ch]:
                start_idx = seen[ch] + 1
            
            max_len = max(i-start_idx+1, max_len)
            seen[ch] = i
        
        return max_len