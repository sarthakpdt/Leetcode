class Solution(object):
    def firstBadVersion(self,n):
        right=n
        left=1
        while (left<=right):
            mid=(left+right)//2
            if (isBadVersion(mid)):
                right=mid-1
            else:
                left=mid+1
        return left