class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for ch in s:
            evaluated = self.__closing_bracket_evaluator(ch)
            # Empty string is returned in case of open brackets which is a falsi value
            if not evaluated: stack.append(ch)
            elif ((not stack) or (stack.pop() != evaluated)): return False
        
        return len(stack) == 0
    
    def __closing_bracket_evaluator(self, s: str) -> str:
        match s:
            case ')':
                return '('
            case '}':
                return '{'
            case ']':
                return '['
            case _:
                return ''