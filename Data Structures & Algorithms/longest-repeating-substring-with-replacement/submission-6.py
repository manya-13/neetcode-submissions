class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d = {}
        l = 0
        res = 0
        for i in range(len(s)):
            d[s[i]] = d.get(s[i], 0) + 1
            max_v = max([v for v in d.values()])
            while (i-l+1) - max_v > k:
                d[s[l]] -=1
                l+=1
            res = max(res, i-l+1) 
            
        return res



            
