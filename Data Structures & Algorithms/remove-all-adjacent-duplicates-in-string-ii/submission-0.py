class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        if k == 1: return s
        stack = []
        
        for ch in s:
            if len(stack) >= k-1 and self.__check_last_k_equal(stack, k, ch):
                for j in range(k-1): stack.pop()
            else:
                stack.append(ch)
            
        return ''.join(stack)
    
    def __check_last_k_equal(self, stack: list, k: int, ch: str) -> bool:
        end = len(stack)-1

        for i in range(k-1):
            if stack[end-i] != ch:
                return False
            
        return True
        