class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        out = defaultdict(list)
        for i in strs:
            a = "".join(sorted(i))
            out[a].append(i)
        return list(out.values())