class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        k= list(s)
        for i in range(len(s)-1):
            if s[i].isalpha() and s[i+1].isdigit():
                k[i+1]=chr(ord(s[i])+int(s[i+1]))
        return "".join(k)