class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = [[]]
        nums = sorted(nums)
        self.__build_subsets(nums, result, len(nums))
        return result

    def __build_subsets(self, nums: List[int], result: List[List[int]], nums_len: int, accum=[], start=0):
        if start >= nums_len: return 

        for i in range(start, nums_len):
            curr = nums[i]
            if i > start and curr == nums[i-1]: continue

            # Add the current element to build a new subset and store a copy.
            accum.append(curr)
            result.append(accum.copy())

            # Recursively explore subsets using only subsequent elements,
            # ensuring each combination is generated once without changing element order.
            self.__build_subsets(nums, result, nums_len, accum, i + 1)

            # Backtrack by removing the last added element to explore other combinations.
            accum.remove(curr)