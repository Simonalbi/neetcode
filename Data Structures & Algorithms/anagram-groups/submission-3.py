class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = dict()

        for s in strs:
            sFreq = [0] * 26
            for char in s:
                sFreq[ord(char) - ord('a')] += 1

            groupKey = tuple(sFreq)
            if groupKey not in groups:
                groups[groupKey] = []

            groups[groupKey].append(s)

        return list(groups.values())