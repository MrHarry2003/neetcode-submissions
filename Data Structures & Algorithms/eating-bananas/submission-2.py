class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles_len = len(piles)
        m_rate = max(piles) # maximum bounded rate

        # So the optimal answer exists between 1 to m_rate.
        # Try the possible candidates using Binary Search.
        low, high = 1, m_rate
        valid_rates, invalid_rates = set(), set()
        while(low <= high):
            mid = low+(high-low)//2
            hours_consumed = self.__find_hours_consumed(piles, mid)

            print(mid)

            if(hours_consumed > h): 
                if((mid+1) in valid_rates): return mid+1
                invalid_rates.add(mid)
                low = mid+1
            else:
                if((mid-1) in invalid_rates or mid == 1): return mid
                valid_rates.add(mid)
                high = mid-1

        return m_rate
    
    def __find_hours_consumed(self, piles: List[int], rate: int) -> int:
        hours_consumed = 0

        for banana in piles:
            hours_consumed += math.ceil(banana/rate)

        return hours_consumed
        