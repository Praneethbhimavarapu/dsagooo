class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        k=list(hamsters)
        count=0
        for i in range(len(k)):
            if k[i]=='H':
                    if (i > 0 and k[i-1] == 'B') or (i+1 < len(k) and k[i+1] == 'B'):
                        continue

                    if i+1<len(k) and k[i+1]=='.':
                        count+=1
                        k[i+1]='B'
                    elif i-1>=0 and k[i-1]=='.':
                        count+=1
                        k[i-1]='B'          
        for i in range(len(k)):
            if k[i] == 'H':
                if (i > 0 and k[i-1] == 'B') or (i+1 < len(k) and k[i+1] == 'B'):
                    continue
                else:
                    return -1
        return count
