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
                    if (i > 0 and k[i-1] == 'B') or (i+1 < len(k) and k[i+1] == 'B'):#b anne undi antey already check iyee natu and already aakada count iyee natu soo skip
                        continue

                    if i+1<len(k) and k[i+1]=='.':#eedi basic logic left right chusthunanu add cheysthunanu count value
                        count+=1
                        k[i+1]='B'
                    elif i-1>=0 and k[i-1]=='.':
                        count+=1
                        k[i-1]='B'          
        for i in range(len(k)):#motham complete ipoyaka motham BBB ledhaa HHH ravalii ala kakunda enka em inaa vasthey aadi sariga ledhu i mean for suppose rendu rabbits tinnagavaluu for case .HHH. annukundam appudu oka rabbit tinnaledhu soo -1 answer okati tinnaleka poyinaa answer -1 vasthadi
            if k[i] == 'H':
                if (i > 0 and k[i-1] == 'B') or (i+1 < len(k) and k[i+1] == 'B'):
                    continue
                else:
                    return -1
        return count
