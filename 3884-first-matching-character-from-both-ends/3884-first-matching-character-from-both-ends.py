class Solution(object):
    def firstMatchingIndex(self, s):
        """
        :type s: str
        :rtype: int
        """
        start=0
        end=len(s)-1
        for i in range(len(s)):
            if s[start]==s[end]:
                return i
                break
            else:
                start+=1
                end-=1
        return -1
