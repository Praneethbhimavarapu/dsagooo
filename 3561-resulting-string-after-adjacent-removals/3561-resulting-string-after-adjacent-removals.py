class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        for ch in s:
            if stack:
                if (abs(ord(stack[-1]) - ord(ch)) == 1
                    or (stack[-1] == 'a' and ch == 'z')
                    or (stack[-1] == 'z' and ch == 'a')):
                    stack.pop()
                else:
                    stack.append(ch)
            else:
                stack.append(ch)
        return ''.join(stack)