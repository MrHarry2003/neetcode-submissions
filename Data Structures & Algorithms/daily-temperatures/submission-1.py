class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        idx_stack = [] # stores warmer temperature indices at any point of index
        result = [0 for i in range(len(temperatures))]

        for i in range(len(temperatures)-1, -1, -1):
            current_temp = temperatures[i]

            while idx_stack and temperatures[idx_stack[-1]] <= current_temp:
                idx_stack.pop()
            
            if idx_stack:
                result[i] = idx_stack[-1]-i

            idx_stack.append(i)
        
        return result