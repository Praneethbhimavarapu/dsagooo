class Solution(object):
    def checkSubarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        prepe=0
        fre={0:-1}
        for i in range(len(nums)):
            prepe+=nums[i]
            fre_i =prepe % k
            if fre_i in fre:
                if i-fre[fre_i]>=2:
                    return True
            else:
                fre[fre_i]=i 
        return False


        