class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        maximum=-1
        main=-1
        for ch in s:
            if ch.isdigit():
                num=int(ch)
                if num>maximum:
                    main=maximum
                    maximum=num
                elif num<maximum and num>main:
                    main=num           
        return main
                