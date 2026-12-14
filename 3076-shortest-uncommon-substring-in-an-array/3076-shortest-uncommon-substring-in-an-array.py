from collections import Counter
class Solution(object):
    def shortestSubstrings(self,arr):
        cnt=Counter()
        sets=[]
        for s in arr:
            sub=set()
            m=len(s)
            for i in range(m):
                for j in range(i+1,m+1):
                    sub.add(s[i:j])
            sets.append(sub)
            for t in sub:
                cnt[t]+=1
        ans=[]
        for sub in sets:
            best=""
            for t in sub:
                if cnt[t]==1:
                    if not best or len(t)<len(best) or (len(t)==len(best) and t<best):
                        best=t
            ans.append(best)
        return ans