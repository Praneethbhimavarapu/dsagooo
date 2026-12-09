class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        maximum=0
        for i in range(len(accounts)):
            k=0
            for j in range(len(accounts[i])):
                k+=accounts[i][j]
                maximum=max(maximum,k)
        return maximum