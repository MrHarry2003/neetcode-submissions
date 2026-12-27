from functools import lru_cache

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        @lru_cache(None)
        def build_parenthesis(num):
            if num == 0:
                return ('',)

            result = []

            for i in range(num):
                left = num - i - 1
                right = i

                left_str_list = build_parenthesis(left)
                right_str_list = build_parenthesis(right)

                for lstr in left_str_list:
                    for rstr in right_str_list:
                        result.append('(' + lstr + ')' + rstr)

            return tuple(result)

        return list(build_parenthesis(n))