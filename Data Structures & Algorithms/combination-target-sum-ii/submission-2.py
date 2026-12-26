class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        candidates = sorted(candidates)
        self.__build_sum_combination(candidates, len(candidates), target, result)
        return result

    def __build_sum_combination(
        self,
        nums: List[int],
        nums_len: int,
        remaining_sum: int,
        result: set(List[int]),
        idx=0,
        accum=[],
    ):
        if remaining_sum == 0 and (not result or accum not in result):
            result.append(accum.copy())
            return

        if remaining_sum < 0 or idx >= nums_len:
            return

        for i in range(idx, nums_len):
            curr = nums[i]

            # Skip duplicate candidates at the same recursion level
            if i > idx and curr == nums[i - 1]:
                continue

            accum.append(curr)
            self.__build_sum_combination(nums, nums_len, remaining_sum - curr, result, i + 1, accum)
            accum.pop()
