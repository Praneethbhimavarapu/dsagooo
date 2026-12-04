class Solution(object):
    def firstMissingPositive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        for i in range(len(nums)):
           if  nums[i]<1:
                continue
           elif nums[i]==1:
                k=i
                while k<len(nums)-1:
                   if nums[k+1] == nums[k] or nums[k+1] == nums[k]+1:
                        k += 1
                   else:
                        break
                return nums[k]+1
                
           else:
                return 1
                break  
        return 1      

