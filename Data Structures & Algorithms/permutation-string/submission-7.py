class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        d1 = Counter(s1)
        print("d1=",d1)

        # window length should be equal to s1.
        l = 0
        if len(s1) > len(s2):
            return False
        for r in range(len(s2)):
            d2 = Counter(s2[l:l+len(s1)])
            print(d2)
            if d2 == d1:
                print(d2)
                return True
            else:
                l+=1
        return False

            
        

        