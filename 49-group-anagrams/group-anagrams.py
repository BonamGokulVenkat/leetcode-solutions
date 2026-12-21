class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        dict1=defaultdict(list)
        for s in strs:
            str1="".join(sorted(s))
            dict1[str1].append(s)
        return list(dict1.values())