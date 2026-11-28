class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        prefix_mul = [1]
        nums_len = len(nums)
        suffix_mul = [1 for i in range(nums_len)]
        pre_acc = 1

        for i in range(1, len(nums)):
            pre_acc *= nums[i-1]
            prefix_mul.append(pre_acc)
            suffix_mul[nums_len-i-1] = (nums[nums_len-i] * suffix_mul[nums_len-i])
        
        for j in range(nums_len):
            result.append(prefix_mul[j]*suffix_mul[j])
        
        return result