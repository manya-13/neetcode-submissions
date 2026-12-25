class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hmap = {}
        for s in strs:  
            sorted_str = ''.join(sorted(s))  
            if sorted_str not in hmap:
                hmap[sorted_str] = [s]
            else:
                hmap[sorted_str].append(s) 
        result = list(hmap.values())
        return result
            
            
            


        
        
        