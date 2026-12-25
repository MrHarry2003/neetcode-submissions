class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = [[]]
        self.__build_subsets(nums, result, len(nums))
        return result
    
    def __build_subsets(self, nums:List[int], result: List[List[int]], nums_len: int, accum=[], start=0):
        if start >= nums_len: return 

        for i in range(start, nums_len):
            # Append the new element in accumulator and append its copy in result list
            accum.append(nums[i])
            result.append(accum.copy())
            # Try other combinations of numbers with this accumulator
            self.__build_subsets(nums, result, nums_len, accum, i+1)
            accum.remove(nums[i])