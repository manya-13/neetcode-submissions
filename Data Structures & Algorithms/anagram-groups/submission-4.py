class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        res = []
        for i in strs:
            freq = [0] * 26
            for j in i:
                if ord(j) >= 97 and ord(j)<= 127:
                    p = ord(j) - 97
                    freq[p] += 1 
            print(freq)
            d[tuple(freq)].append(i)
            
        for i in d.values():
            res.append(i)
        return res

            
        


        
        
            
            
            


        
        
        