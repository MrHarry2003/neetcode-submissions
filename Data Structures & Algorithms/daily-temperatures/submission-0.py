class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        max_items_idx_stack = []
        result = [i for i in range(len(temperatures))]

        for i in range(len(temperatures)-1, -1, -1):
            current_temp = temperatures[i]
            idx_found = -1

            while(len(max_items_idx_stack)):
                item_idx = max_items_idx_stack.pop()
                if temperatures[item_idx] > current_temp:
                    idx_found = item_idx
                    max_items_idx_stack.append(item_idx)
                    break
            
            if idx_found == -1: result[i] = 0
            else: result[i] = idx_found-i
            max_items_idx_stack.append(i)
        
        return result