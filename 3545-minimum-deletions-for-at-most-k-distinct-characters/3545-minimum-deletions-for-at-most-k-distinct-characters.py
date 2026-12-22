class Solution(object):
    def minDeletion(self, s, k):
        mp={}
        for ch in s:
            mp[ch]=mp.get(ch,0)+1
        freq=sorted(mp.values())
        ans=0
        while (len(freq)>k):
            ans+=freq[0]
            freq.pop(0)
        return ans