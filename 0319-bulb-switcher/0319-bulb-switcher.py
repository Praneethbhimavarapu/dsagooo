class Solution(object):
    def bulbSwitch(self, n):
        """
        :type n: int
        :rtype: int
        """
        i=1
        ans=0
        while i*i<=n:
            ans+=1
            i+=1
        return ans