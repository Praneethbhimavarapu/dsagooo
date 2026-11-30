class Solution(object):
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n<3:
            return n
        else:
            a=1
            b=2
            ans=0
            for i in range(2,n):
                ans=a+b
                a=b
                b=ans
            return ans
