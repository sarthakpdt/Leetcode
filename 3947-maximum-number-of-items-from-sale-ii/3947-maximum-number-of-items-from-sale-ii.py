import bisect
class Solution(object):
    def maximumSaleItems(self,items,budget):
        n=len(items)
        freq=[0]*(n+1)
        minprice=float('inf')
        for factor,price in items:
            freq[factor]+=1
            minprice=min(minprice,price)
        divcnt=[0]*(n+1)
        for i in range(1,n+1):
            for j in range(i,n+1,i):
                divcnt[i]+=freq[j]
        arr=[]
        for factor,price in items:
            d=divcnt[factor]-1
            if (price<2*minprice and d>0):
                arr.append((price,d))
        arr.sort()
        pref_count=[]
        pref_sum=[]
        count=0
        total=0
        for price,d in arr:
            count+=d
            total+=price*d
            pref_count.append(count)
            pref_sum.append(total)
        def getCost(k):
            b=min(k//2,count)
            bonus=0
            if (b>0):
                idx=bisect.bisect_left(pref_count,b)
                before=0
                if (idx>0):
                    before=pref_count[idx-1]
                    bonus=pref_sum[idx-1]
                bonus+=(b-before)*arr[idx][0]
            return bonus+(k-2*b)*minprice
        left=0
        right=2*(budget//minprice)
        while (left<right):
            mid=(left+right+1)//2
            if (getCost(mid)<=budget):
                left=mid
            else:
                right=mid-1
        return left