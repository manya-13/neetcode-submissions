class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ''
        for i in strs:
            s += str(len(i)) + '#' + i
        return ''.join(s)
    def decode(self, s: str) -> List[str]:
        i = 0
        n = len(s)
        res = []
        while i < n:
            j = i
            while s[j] != '#':
                j +=1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            res.append(s[i:j])
            i = j
        return res


            
        

        
        


