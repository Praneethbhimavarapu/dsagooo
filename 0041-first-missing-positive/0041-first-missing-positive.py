class Solution(object):
    def firstMissingPositive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        k=1
        for i in nums:
            if i<k:
                continue
            elif i==k:
                k+=1
            else:
                return k
                break
        return k
                   

