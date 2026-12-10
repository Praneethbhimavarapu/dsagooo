class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        buytime=prices[0]
        profit=0
        for i in range(1,len(prices)):
            todayprofit=prices[i]-buytime
            profit=max(todayprofit,profit)
            buytime=min(buytime,prices[i])
        return profit