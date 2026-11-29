class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort() # sort the array
        nums_len = len(nums)
        last_num = math.inf

        for i in range(0, nums_len-2):
            num = nums[i]
            if(num == last_num): continue

            start = i+1
            end = nums_len-1
            res = []

            while(end > start):
                num2 = nums[start]; num3 = nums[end]
                if(len(res) > 0 and res[1] == num2): 
                    start += 1;
                    continue
                three_sum = num + num2 + num3

                if(three_sum == 0): 
                    res = [num, num2, num3]
                    result.append(res)
                    start += 1; end -= 1
                elif(three_sum > 0): end -= 1
                else: start += 1
            
            last_num = num

        return result
        