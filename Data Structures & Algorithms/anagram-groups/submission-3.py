from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        acc = defaultdict(list)

        for st in strs:
            key = tuple(sorted(st))
            acc[key].append(st)
        
        for value in acc.values():
            result.append(value)

        return result