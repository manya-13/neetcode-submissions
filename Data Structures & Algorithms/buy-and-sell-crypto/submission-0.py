class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dif = 0
        max_price= 0
        for i in range(1, len(prices)):
            s = max(prices[i:len(prices)])
            print(s)
            b = min(prices[0:i])
            print(b)
            dif = s - b
            print(dif)
            max_price = max(max_price, dif)
        return max_price


        