class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        chars = list(s)

        def shift(c, x):
            return chr(ord(c) + x)

        for i in range(1, len(chars), 2):
            chars[i] = shift(chars[i - 1], int(chars[i]))

        return "".join(chars)