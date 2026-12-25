class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ds, dt = {}, {}
        for sd in s:
            ds[sd] = ds.get(sd, 0) + 1
        for td in t:
            dt[td] = dt.get(td, 0) + 1
        
        return ds == dt
