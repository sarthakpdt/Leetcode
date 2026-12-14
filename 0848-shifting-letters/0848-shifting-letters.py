class Solution(object):
    def shiftingLetters(self, s, shifts):
        n=len(s)
        a=list(s)
        tot=0
        for i in range(n-1, -1, -1):
            tot=(tot+shifts[i])%26
            a[i]=chr((ord(a[i])-97+tot)%26+97)
        return ''.join(a)