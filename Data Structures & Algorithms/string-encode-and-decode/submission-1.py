class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            length = len(s)
            encoded += str(length) + "#" + s
        return encoded

    def decode(self, s: str) -> List[str]:
        decode = []
        i = 0
        while i < len(s):
            indexOfwordLen = s.find("#", i)
            print(indexOfwordLen)
            wordLen = int(s[i:indexOfwordLen])
            print(wordLen)
            word = s[indexOfwordLen + 1 : indexOfwordLen + wordLen + 1]
            decode.append(word)
            jumpToNext = indexOfwordLen + 1 + wordLen
            i = jumpToNext
        return decode
