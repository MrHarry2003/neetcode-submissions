class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        self.__build_sum_combinations(nums, len(nums), target, result)
        return result

    def __build_sum_combinations(
        self,
        nums: List[int],
        nums_len: int,
        target: int,
        result: List[List[int]],
        sum_accum=0,
        accum_elements=[],
        idx=0,
    ):
        if idx >= nums_len:
            return

        for i in range(idx, nums_len):
            curr = nums[i]
            no_of_iters = (target - sum_accum) // curr
            loop_ran = 0

            for j in range(no_of_iters):
                new_sum = sum_accum + (j + 1) * curr
                accum_elements.append(curr)

                loop_ran += 1
                if new_sum == target:
                    result.append(accum_elements.copy())
                    break
                elif new_sum < target:
                    self.__build_sum_combinations(
                        nums,nums_len,target,result,new_sum,accum_elements.copy(),i+1
                    )
                else:
                    break
            
            # Backtracking ~ Removing combinations made up in above iterations
            for j in range(loop_ran):
                accum_elements.pop(-1)
