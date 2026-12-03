
from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(t) > len(s):
            return ""

        required_freq = Counter(t)
        window = {}

        required = len(required_freq)
        formed = 0

        left = 0
        min_len = float('inf')
        result = ""

        for right in range(len(s)):
            ch = s[right]

            # Expand window
            if ch in required_freq:
                window[ch] = window.get(ch, 0) + 1

                if window[ch] == required_freq[ch]:
                    formed += 1

            # Shrink while valid
            while formed == required:
                ch_left = s[left]

                if ch_left in required_freq:
                    if window[ch_left] == required_freq[ch_left]:
                        formed -= 1
                        window_len = right - left + 1
                        if window_len < min_len:
                            min_len = window_len
                            result = s[left:right + 1]

                    window[ch_left] -= 1

                left += 1

        return result
