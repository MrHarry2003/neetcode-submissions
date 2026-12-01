class Solution:
    # Key intuition: window length - max frequency <= k
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        max_freq = 0
        max_len = 0

        for right in range(len(s)):
            ch = s[right]
            count[ch] = count.get(ch, 0) + 1
            freq = count[ch]
            max_freq = max(max_freq, freq)
            
            # (right - left + 1) is window length
            # window length - max_freq gives replacement needed
            # We shrink the window if replacement needed is more than k
            while (right - left + 1) - max_freq > k:
                count[s[left]] -= 1
                left += 1

            max_len = max(max_len, right - left + 1)
            
        return max_len