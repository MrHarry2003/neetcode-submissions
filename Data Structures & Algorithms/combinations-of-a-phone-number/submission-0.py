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

        def build_combinations(digit_idx: int, letter_idx: int, accum: List[str]):
            if len(accum) >= digits_len:
                combinations.append("".join(accum))
                return

            letters = self.__digit_map[digits[digit_idx]]
            for i in range(letter_idx, len(letters)):
                accum.append(letters[i])
                build_combinations(digit_idx + 1, 0, accum)
                accum.pop()

        build_combinations(0, 0, [])
        return combinations
