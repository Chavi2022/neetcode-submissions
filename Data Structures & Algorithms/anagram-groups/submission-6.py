class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ol = defaultdict(list)
        for s in strs:
            key = ''.join(sorted(s))
            ol[key].append(s)
        return list(ol.values())