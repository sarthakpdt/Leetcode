class Solution(object):
    def canMakePaliQueries(self,s,queries):
        pref=[0]
        cur=0
        for c in s:
            cur^=1<<(ord(c)-97)
            pref.append(cur)
        return [bin(pref[r+1]^pref[l]).count('1')//2<=k for l,r,k in queries]