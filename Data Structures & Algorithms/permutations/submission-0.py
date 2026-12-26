class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result, nums_len = [], len(nums)

        def backtrack(idx: int=0, accum: List[int]=[], used=set()):
            if len(accum) == nums_len:
                result.append(accum.copy())
                return
            
            for i in range(idx, nums_len):
                for num in nums:
                    if num in used: continue
                    accum.append(num)
                    used.add(num)
                    backtrack(i+1, accum, used)
                    accum.pop()
                    used.remove(num)
        
        backtrack()
        return result
                
                