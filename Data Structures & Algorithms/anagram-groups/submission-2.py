class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # sorting = Time Complexity: O(m* nlogn), SpaceComplexity: O(m*n)
        # res = defaultdict(list)
        # for s in strs:
        #     sortedS = ''.join(sorted(s))
        #     res[sortedS].append(s)
        # return list(res.values())

        #hashtable
        res = defaultdict(list)
        for i in strs:
            freq = [0] * 26
            for c in i:
                freq[ord(c) - ord('a')] += 1
            res[tuple(freq)].append(i)
        return list(res.values())

        


        
        
            
            
            


        
        
        