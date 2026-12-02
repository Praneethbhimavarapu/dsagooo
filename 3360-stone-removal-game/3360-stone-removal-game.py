class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """
        k=10
        count=0
        while n>=k:
          n-=k
          k-=1
          count+=1
        if count%2==1:
            return True
        else:
            return False
        
        
