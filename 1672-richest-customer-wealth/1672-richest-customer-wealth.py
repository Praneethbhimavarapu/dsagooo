class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        maximum=0
        for i in accounts:
            k=sum(i)
            maximum=max(k,maximum)
        return maximum