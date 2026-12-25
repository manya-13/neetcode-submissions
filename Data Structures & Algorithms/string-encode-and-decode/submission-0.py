class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedstr = ""
        for s in strs:
            encodedstr += str(len(s)) + "#" + s
        return encodedstr
    def decode(self, s: str) -> List[str]:
        decodedstr = []
        i = 0
        print(len(s))
        while i < len(s):
            j = i 
            while s[j]!="#":
                j += 1
            lengthstr = int(s[i:j])
            i = j + 1
            j = i + lengthstr
            decodedstr.append(s[i:j])
            i = j
        return decodedstr
        
            


