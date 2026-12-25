class Solution:
    def minWindow(self, s: str, t: str) -> str:
        countT, window = {}, {}

        # for getting the char frequencies of 't'
        for i in range(len(t)):
            countT[t[i]] = countT.get(t[i], 0) + 1
        
        left = 0
        res, reslen = [-1, -1], float('inf')
        have, need = 0, len(countT)
       
        for right in range(len(s)):
            i = s[right]
            window[i] = window.get(i, 0) + 1

            if i in countT and window[i] == countT[i]:
                have+=1
            while have == need:
                if right - left +1 < reslen:
                    res = [left, right]
                    reslen = right - left + 1
                window[s[left]] -=1
                if s[left] in countT and window[s[left]] < countT[s[left]]:
                    have -=1
                left+=1
        left, right = res
        return s[left: right+1] if reslen != float('inf') else ""
                
