class Solution(object):
    def isValid(self,s):
        st=[]
        for c in s:
            st.append(c)
            if len(st)>=3 and st[-3:]==['a','b','c']:
                del st[-3:]
        return not st