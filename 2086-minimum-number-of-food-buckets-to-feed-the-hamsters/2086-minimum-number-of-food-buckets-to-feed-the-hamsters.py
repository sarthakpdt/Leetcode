class Solution(object):
    def minimumBuckets(self,hamsters):
        n=len(hamsters)
        count=0
        i=0
        while (i<n):
            if (hamsters[i]=='H'):
                if (i+1<n and hamsters[i+1]=='.'):
                    count+=1
                    i+=3
                elif (i>0 and hamsters[i-1]=='.'):
                    count+=1
                    i+=1
                else:
                    return -1
            else:
                i+=1

        return count