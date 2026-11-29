class Solution:
    def isPalindrome(self, s: str) -> bool:
        str_len = len(s)
        mid = str_len//2
        start_pointer = 0
        end_pointer = str_len-1
        s = s.lower()

        while end_pointer > start_pointer:
            if(not s[start_pointer].isalnum()): start_pointer += 1; continue
            if(not s[end_pointer].isalnum()): end_pointer -= 1; continue
            if(s[start_pointer].lower()!=s[end_pointer].lower()):
                return False
            start_pointer += 1;
            end_pointer -= 1;

        return True
        