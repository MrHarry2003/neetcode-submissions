class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        def build_parenthesis(num=n):
            if num == 0: return ['']
            if num == 1: return ['()']
            result = []

            for i in range(num):
                left = num-i-1
                right = i

                left_str_list = build_parenthesis(left) 
                right_str_list = build_parenthesis(right)

                for lstr in left_str_list:
                    new_lstr = '(' + lstr + ')'

                    for rstr in right_str_list:
                        new_combo = new_lstr+rstr
                        result.append(new_combo)
            
            return result

        return build_parenthesis()