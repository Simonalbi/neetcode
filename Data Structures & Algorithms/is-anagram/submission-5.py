class Solution:
    def getCharMap(self, s: str) -> dict:
        charMap = dict()
        for char in s:
            charMap[char] = charMap.get(char, 0) + 1

        return charMap

    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        sMap = self.getCharMap(s)
        tMap = self.getCharMap(t)

        for char, sOcc in sMap.items():
            tOcc = tMap.get(char, 0)
            if sOcc != tOcc:
                return False

        return True
