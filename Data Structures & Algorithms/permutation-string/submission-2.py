class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1): return False
        counter_s1 = Counter(s1)
        ch_present = set(s1)

        for i in range(len(s1)):
            ch = s2[i]

            if ch in ch_present:
                counter_s1[ch] = counter_s1.get(ch,0)-1
                if counter_s1[ch] == 0: del counter_s1[ch]

        if(len(counter_s1) == 0): return True
        
        start = 0; end = len(s1)
        while(end < len(s2)):
            ch_end = s2[end]
            ch_start = s2[start]

            if ch_start in ch_present:
                counter_s1[ch_start] = counter_s1.get(ch_start,0)+1
            if ch_end in ch_present:
                counter_s1[ch_end] = counter_s1.get(ch_end,0)-1

            if(counter_s1[ch_end] == 0): del counter_s1[ch_end]
            if(counter_s1[ch_start] == 0): del counter_s1[ch_start]
            
            if(len(counter_s1) == 0): return True
            start += 1; end += 1
        
        return False