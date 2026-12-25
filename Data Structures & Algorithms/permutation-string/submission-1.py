class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        d1 = {}
        
        for i in range(len(s1)):
            d1[s1[i]] = d1.get(s1[i], 0) + 1
        print(d1)
        n = len(s1)

        for i in range(len(s2)):
            j = n
            d2 = {}
            if i+j <= len(s2):
                for k in range(i, i+j):
                    d2[s2[k]] = d2.get(s2[k], 0) +1
                print(d2)
                if d1 == d2:
                    return True
        return False
