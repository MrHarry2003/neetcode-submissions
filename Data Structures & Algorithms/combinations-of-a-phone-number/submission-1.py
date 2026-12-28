class Solution:
    def __init__(self):
        self.__digit_map = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"],
        }

    def letterCombinations(self, digits: str) -> List[str]:
        if not digits: return []
        digits_len = len(digits)
        combinations = []

        def build_combinations(digit_idx: int=0, accum: List[str]=[]):
            if digit_idx >= digits_len:
                combinations.append("".join(accum))
                return

            letters = self.__digit_map[digits[digit_idx]]
            for letter in letters:
                accum.append(letter)
                build_combinations(digit_idx + 1, accum)
                accum.pop() # Backtrack

        build_combinations()
        return combinations
