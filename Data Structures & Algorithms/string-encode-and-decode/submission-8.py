class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        
        for s in strs:
            encoded += f"{len(s)}:{s}"

        return encoded

    def decode(self, s: str) -> List[str]:
        decoded = []

        # 5:Hello5:World
        
        i = 0
        while i < len(s):
            j = i
            while s[j] != ":":
                j += 1

            toRead = int(s[i:j])
            i = j + 1
            j += toRead

            word = ""
            while i <= j:
                word += s[i]
                i += 1

            decoded.append(word)

        return decoded