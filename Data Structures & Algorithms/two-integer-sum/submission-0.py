class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pre_sum = defaultdict(list)

        for j in range(len(nums)):
            partial = target - nums[j]
            existing_partial = pre_sum[partial]

            if(len(existing_partial)>0):
                return [existing_partial[0], j]
            else:
                pre_sum[nums[j]].append(j)

        return []