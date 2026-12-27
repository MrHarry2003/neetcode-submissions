class Solution:
    def partition(self, s: str) -> List[List[str]]:
        s_len = len(s)
        result = []
        
        def build_subsets(start: int=0, accum: List[str]=[]):
            if start >= s_len: return
            sub_word = ''

            for i in range(start, s_len):
                sub_word += s[i]
                if not self.is_palindrome(sub_word): continue
                # Append the sub word to accumulator if valid palindrome
                accum.append(sub_word)
                build_subsets(i+1, accum)
                # If we reached the end with valid palindromic values
                if i == s_len-1: result.append(accum.copy())
                # Backtrack
                accum.pop()
        
        build_subsets()
        return result
    
    def is_palindrome(self, s: str) -> bool:
        s_len = len(s)
        mid = s_len//2

        for start in range(mid):
            end = s_len-start-1
            if s[start] != s[end]: return False
        
        return True