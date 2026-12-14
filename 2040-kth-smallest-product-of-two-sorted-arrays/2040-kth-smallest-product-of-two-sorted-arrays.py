from bisect import bisect_right,bisect_left
class Solution(object):
    def kthSmallestProduct(self,nums1,nums2,k):
        if len(nums1)>len(nums2):
            nums1,nums2=nums2,nums1
        n2=len(nums2)
        def count(x):
            cnt=0
            for a in nums1:
                if a>0:
                    cnt+=bisect_right(nums2,x//a)
                elif a<0:
                    q=-(-x//a) if x>=0 else (-x+(-a)-1)//(-a)
                    t=(x+a+1)//a
                    cnt+=n2-bisect_left(nums2,t)
                else:
                    if x>=0:
                        cnt+=n2
            return cnt
        l,r=-10**10,10**10
        while l<r:
            m=(l+r)//2
            if count(m)>=k:
                r=m
            else:
                l=m+1
        return l