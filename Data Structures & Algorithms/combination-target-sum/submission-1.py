class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        self.__build_sum_combinations(nums, len(nums), target, result)
        return result

    def __build_sum_combinations(self, nums: List[int], nums_len: int, remaining_sum: int, result: List[List[int]], idx=0, path=[]):
        if remaining_sum == 0:
            result.append(path.copy())
            return
        
        for i in range(idx, nums_len):
            curr = nums[i]
            if curr > remaining_sum: continue

            path.append(curr)
            # Reusing the current element while avoiding duplicate combinations.
            self.__build_sum_combinations(nums,nums_len,remaining_sum-curr,result,i,path)
            # Backtrack: Remove the current element to explore other combinations.
            path.pop()