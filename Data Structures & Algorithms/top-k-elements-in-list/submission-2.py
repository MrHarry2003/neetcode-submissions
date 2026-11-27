class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        freq_counter = Counter(nums)
        total_len = len(nums)
        bucket_list = [[] for i in range(total_len+1)]

        for key, value in freq_counter.items():
            bucket_list[value].append(key)
        
        for j in range(total_len,0,-1):
            if(len(bucket_list[j]) > 0):
                result.extend(bucket_list[j])
            
            if(len(result) == k): return result
        
        return result





        
        
        