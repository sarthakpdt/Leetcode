class Solution(object):
    def longestWord(self, words):
        seen={''}
        ans=''
        for w in sorted(words):
            if w[:-1] in seen:
                seen.add(w)
                if len(w)>len(ans):
                    ans=w
        return ans