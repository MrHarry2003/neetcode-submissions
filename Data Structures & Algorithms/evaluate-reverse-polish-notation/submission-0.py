class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        num_stack = []

        for token in tokens:
            if self.__is_valid_int(token):
                num_stack.append(int(token))
            else:
                num2 = num_stack.pop()
                num1 = num_stack.pop()
                res = self.__evaluate_operation(token, num1, num2)
                num_stack.append(res)
        
        return num_stack.pop()
    
    # Helper function to evaluate arithmetic expression
    def __evaluate_operation(self, operator: str, num1: int, num2: int) -> int:
        match(operator):
            case '+':
                return num1+num2
            case '-':
                return num1-num2
            case '*':
                return num1*num2
            # Integer division truncates towards zero, not towards negative infinity.
            # Use int(a / b) instead of a // b because Python's // performs floor division.
            case '/':
                return int(num1/num2)
            case _:
                raise ValueError(f"Invalid operator: {token}")
    
    # Helper function to identify numerical values in form of str
    def __is_valid_int(self, token: str) -> bool:
        try:
            token_int = int(token)
            return True
        except:
            return False